from __future__ import annotations

import argparse
import json

from .alert_plus_compare import compare_data_mode_runs, compare_saved_event_run
from .alert_plus_pipeline import run_alert_plus_event
from .benchmark import (
    clean_verified_raw_responses,
    download_continuous_monthly_chunks,
    run_continuous_benchmark_from_chunks,
    run_event_benchmark,
    run_yearly_continuous_benchmark,
)
from .config import load_config
from .ingest import download_gle77
from .live import run_live
from .network_alerts import run_network_alerts
from .n_sigma_audit import audit_n_sigma
from .phase1 import (
    run_phase1_batch,
    run_phase1_event,
    write_phase1_summary,
    write_station_threshold_config_report,
)
from .public_site import build_public_site
from .reporting import plot_ingest, summarize_ingest
from .replay import run_alert_plus_replay
from .sensitivity import run_sensitivity
from .station_alerts import run_station_alerts


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="glealert")
    subparsers = parser.add_subparsers(dest="command", required=True)
    download = subparsers.add_parser("download", help="Retrieve and normalize GLE77 NMDB data")
    download.add_argument("--config", required=True)
    download.add_argument("--force", action="store_true", help="Ignore cached raw responses")
    summarize = subparsers.add_parser("summarize", help="Write ingest coverage QC summaries")
    summarize.add_argument("--input", required=True)
    summarize.add_argument("--output", required=True)
    plot = subparsers.add_parser("plot-ingest", help="Write static ingest QC plots and report")
    plot.add_argument("--input", required=True)
    plot.add_argument("--output", required=True)
    plot.add_argument("--baseline-hours", type=float, default=6.0)
    station_alerts = subparsers.add_parser(
        "station-alerts", help="Compute station-level threshold alert events"
    )
    station_alerts.add_argument("--input", required=True)
    station_alerts.add_argument("--config", required=True)
    station_alerts.add_argument("--output", required=True)
    station_alerts.add_argument("--baseline-minutes", type=int, default=60)
    station_alerts.add_argument("--baseline-delay-minutes", type=int, default=5)
    station_alerts.add_argument("--default-n-sigma", type=float)
    station_alerts.add_argument("--extreme-spike-threshold-pct", type=float)
    station_alerts.add_argument("--alert-cooldown-minutes", type=int)
    station_alerts.add_argument("--station-set")
    network_alerts = subparsers.add_parser(
        "network-alerts", help="Compute network General Alerts"
    )
    network_alerts.add_argument("--summary", required=True)
    network_alerts.add_argument("--times", required=True)
    network_alerts.add_argument("--output", required=True)
    network_alerts.add_argument("--window-minutes", type=int, default=15)
    network_alerts.add_argument(
        "--network-mode",
        choices=("single_event", "continuous_benchmark"),
        default="single_event",
    )
    network_alerts.add_argument(
        "--network-cooldown-minutes", type=int, default=360
    )
    phase1_event = subparsers.add_parser(
        "phase1-run-event", help="Run the Phase 1 baseline for one catalog event"
    )
    phase1_event.add_argument("--event-id", required=True)
    phase1_event.add_argument("--events", required=True)
    phase1_event.add_argument("--station-config", required=True)
    phase1_event.add_argument("--station-set")
    phase1_event.add_argument("--output-root", required=True)
    phase1_event.add_argument("--report-root", required=True)
    phase1_event.add_argument("--force", action="store_true")
    phase1_event.add_argument(
        "--network-mode",
        choices=("single_event", "continuous_benchmark"),
    )
    phase1_event.add_argument("--network-cooldown-minutes", type=int)
    phase1_batch = subparsers.add_parser(
        "phase1-run-batch", help="Run every Phase 1 catalog event independently"
    )
    phase1_batch.add_argument("--events", required=True)
    phase1_batch.add_argument("--station-config", required=True)
    phase1_batch.add_argument("--station-set")
    phase1_batch.add_argument("--output-root", required=True)
    phase1_batch.add_argument("--report-root", required=True)
    phase1_batch.add_argument("--force", action="store_true")
    phase1_batch.add_argument(
        "--network-mode",
        choices=("single_event", "continuous_benchmark"),
    )
    phase1_batch.add_argument("--network-cooldown-minutes", type=int)
    sensitivity = subparsers.add_parser(
        "phase1-sensitivity", help="Run the bounded Phase 1 sensitivity grid"
    )
    sensitivity.add_argument("--event-id", default="GLE77")
    sensitivity.add_argument("--input", required=True)
    sensitivity.add_argument("--station-config", required=True)
    sensitivity.add_argument("--output", required=True)
    n_sigma_audit = subparsers.add_parser(
        "audit-n-sigma", help="Audit configured n_sigma and threshold arithmetic"
    )
    n_sigma_audit.add_argument("--features", required=True)
    n_sigma_audit.add_argument("--station-config", required=True)
    n_sigma_audit.add_argument("--station-set", required=True)
    n_sigma_audit.add_argument("--output", required=True)
    alert_plus_event = subparsers.add_parser(
        "alert-plus-run-event", help="Run the canonical 2014 Alert Plus reproduction"
    )
    alert_plus_event.add_argument("--config", required=True)
    alert_plus_event.add_argument("--event-id", required=True)
    alert_plus_event.add_argument(
        "--data-mode",
        choices=("offline_revori", "historical_ori"),
        default="offline_revori",
    )
    alert_plus_event.add_argument(
        "--algorithm-mode",
        choices=("canonical", "legacy_qc"),
        default="canonical",
    )
    alert_plus_event.add_argument("--output-root", default="reports/alert_plus")
    alert_plus_event.add_argument(
        "--input",
        help="Reuse a normalized Parquet input and its retrieval manifest",
    )
    alert_plus_event.add_argument("--overwrite", action="store_true")
    alert_plus_event.add_argument("--force", action="store_true")
    alert_plus_compare = subparsers.add_parser(
        "alert-plus-compare-event", help="Regenerate a publication comparison"
    )
    alert_plus_compare.add_argument("--config", required=True)
    alert_plus_compare.add_argument("--event-id", required=True)
    alert_plus_compare.add_argument("--run-dir", required=True)
    alert_plus_compare.add_argument("--other-run-dir")
    alert_plus_compare.add_argument("--output-root")
    alert_plus_compare.add_argument("--overwrite", action="store_true")
    alert_plus_replay = subparsers.add_parser(
        "alert-plus-replay", help="Replay station observations by arrival/server time"
    )
    alert_plus_replay.add_argument("--config", required=True)
    alert_plus_replay.add_argument("--input", required=True)
    alert_plus_replay.add_argument("--go-back-n-minutes", type=int, required=True)
    alert_plus_replay.add_argument("--output-root", required=True)
    alert_plus_replay.add_argument("--overwrite", action="store_true")
    alert_plus_benchmark = subparsers.add_parser(
        "alert-plus-run-benchmark", help="Run event or continuous Alert Plus benchmarks"
    )
    alert_plus_benchmark.add_argument("--config", required=True)
    alert_plus_benchmark.add_argument(
        "--benchmark-kind", choices=("events", "continuous"), default="events"
    )
    alert_plus_benchmark.add_argument(
        "--data-mode",
        choices=("offline_revori", "historical_ori"),
        default="offline_revori",
    )
    alert_plus_benchmark.add_argument(
        "--validation-group",
        choices=("development_reproduction", "post_publication_validation"),
        default="post_publication_validation",
    )
    alert_plus_benchmark.add_argument(
        "--event-id", action="append", dest="event_ids",
        help="Restrict an event benchmark; repeat for multiple events",
    )
    alert_plus_benchmark.add_argument("--input", nargs="*")
    alert_plus_benchmark.add_argument("--start")
    alert_plus_benchmark.add_argument("--end")
    alert_plus_benchmark.add_argument("--download-root", default="data/alert_plus_continuous")
    alert_plus_benchmark.add_argument("--output-root", default="reports/alert_plus")
    alert_plus_benchmark.add_argument("--overwrite", action="store_true")
    alert_plus_benchmark.add_argument("--force", action="store_true")
    alert_plus_benchmark.add_argument(
        "--store-station-states", choices=("alerts", "all"), default="alerts"
    )
    alert_plus_benchmark.add_argument("--episode-gap-hours", type=int, default=6)
    alert_plus_benchmark.add_argument(
        "--yearly", action="store_true", help="Run continuous validation one recoverable year at a time"
    )
    alert_plus_benchmark.add_argument(
        "--no-resume", action="store_true", help="Do not reuse completed yearly outputs"
    )
    alert_plus_live = subparsers.add_parser(
        "alert-plus-live", help="Run the near-real-time canonical Alert Plus service"
    )
    alert_plus_live.add_argument("--config", required=True)
    alert_plus_live.add_argument("--database")
    alert_plus_live.add_argument("--host")
    alert_plus_live.add_argument("--port", type=int)
    alert_plus_live.add_argument(
        "--once", action="store_true", help="Poll, calculate and exit"
    )
    alert_plus_live.add_argument(
        "--no-http", action="store_true", help="Disable the status HTTP server"
    )
    clean_raw = subparsers.add_parser(
        "alert-plus-clean-raw", help="Verify hashes before explicitly deleting cached raw responses"
    )
    clean_raw.add_argument("--manifest", action="append", required=True)
    clean_raw.add_argument("--delete", action="store_true")
    public_site = subparsers.add_parser(
        "build-public-site", help="Generate the static GLE59-GLE77 evidence site"
    )
    public_site.add_argument("--config", required=True)
    public_site.add_argument("--results-root", required=True)
    public_site.add_argument("--output", default="docs/generated")
    public_site.add_argument(
        "--quiet-metrics", help="Optional continuous-scan confusion_metrics.json"
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "download":
        config = load_config(args.config)
        table_path, manifest_path, table = download_gle77(config, force=args.force)
        print(f"rows={len(table)}")
        print(f"stations={table['station'].nunique()}")
        print(f"missing={int(table['is_missing'].sum())}")
        print(f"table={table_path}")
        print(f"manifest={manifest_path}")
    elif args.command == "summarize":
        paths = summarize_ingest(args.input, args.output)
        for path in paths:
            print(path)
    elif args.command == "plot-ingest":
        paths = plot_ingest(args.input, args.output, baseline_hours=args.baseline_hours)
        print(f"outputs={len(paths)}")
        print(f"report={paths[-1]}")
    elif args.command == "station-alerts":
        feature_path, report_path, summary, event_times = run_station_alerts(
            args.input,
            args.config,
            args.output,
            baseline_minutes=args.baseline_minutes,
            baseline_delay_minutes=args.baseline_delay_minutes,
            default_n_sigma=args.default_n_sigma,
            extreme_spike_threshold_pct=args.extreme_spike_threshold_pct,
            alert_cooldown_minutes=args.alert_cooldown_minutes,
            station_set=args.station_set,
        )
        print(f"features={feature_path}")
        print(f"raw_station_alert_events={int(summary['raw_alert_events'].sum())}")
        print(f"cleaned_station_alert_events={int(summary['cleaned_alert_events'].sum())}")
        print(f"stations_with_events={int((summary['cleaned_alert_events'] > 0).sum())}")
        print(f"report={report_path}")
    elif args.command == "network-alerts":
        alerts_path, report_path, timeline_path, alerts = run_network_alerts(
            args.summary,
            args.times,
            args.output,
            window_minutes=args.window_minutes,
            network_mode=args.network_mode,
            network_cooldown_minutes=args.network_cooldown_minutes,
        )
        print(f"general_alerts={len(alerts)}")
        print(f"alerts={alerts_path}")
        print(f"timeline={timeline_path}")
        print(f"report={report_path}")
    elif args.command == "phase1-run-event":
        result = run_phase1_event(
            args.event_id,
            args.events,
            args.station_config,
            args.output_root,
            args.report_root,
            force=args.force,
            network_mode=args.network_mode,
            network_cooldown_minutes=args.network_cooldown_minutes,
            station_set=args.station_set,
        )
        summary_path, _, _ = write_phase1_summary([result], args.report_root)
        threshold_report = write_station_threshold_config_report(
            args.station_config, args.events, args.report_root
        )
        print(f"event={result['event_id']}")
        print(f"general_alert_time={result['general_alert_time'] or 'None'}")
        print(f"summary={summary_path}")
        print(f"threshold_config_report={threshold_report}")
    elif args.command == "phase1-run-batch":
        summary_path, report_path, summary = run_phase1_batch(
            args.events,
            args.station_config,
            args.output_root,
            args.report_root,
            force=args.force,
            network_mode=args.network_mode,
            network_cooldown_minutes=args.network_cooldown_minutes,
            station_set=args.station_set,
        )
        print(f"events={len(summary)}")
        print(f"successful={int(summary['network_alert_status'].eq('ok').sum())}")
        print(f"summary={summary_path}")
        print(f"report={report_path}")
    elif args.command == "phase1-sensitivity":
        summary_path, report_path, summary = run_sensitivity(
            args.input,
            args.station_config,
            args.output,
            event_id=args.event_id,
        )
        print(f"combinations={len(summary)}")
        print(f"summary={summary_path}")
        print(f"report={report_path}")
    elif args.command == "audit-n-sigma":
        result = audit_n_sigma(
            args.features,
            args.station_config,
            args.station_set,
            args.output,
        )
        print(f"audit_result={'PASS' if result.passed else 'FAIL'}")
        print(f"stations={len(result.station_results)}")
        print(
            "threshold_arithmetic_mismatches="
            f"{int(result.station_results['threshold_arithmetic_mismatches'].sum())}"
        )
        print(f"report={result.report_path}")
        if not result.passed:
            raise SystemExit(1)
    elif args.command == "alert-plus-run-event":
        result = run_alert_plus_event(
            args.config,
            args.event_id,
            data_mode=args.data_mode,
            algorithm_mode=args.algorithm_mode,
            output_root=args.output_root,
            overwrite=args.overwrite,
            force_download=args.force,
            input_path=args.input,
        )
        print(f"event={result.event_id}")
        print(f"general_alert_time={result.general_alert_time or 'None'}")
        print(f"scientific_acceptance={result.scientific_acceptance}")
        print(f"output={result.output_dir}")
        print(f"manifest={result.run_manifest}")
    elif args.command == "alert-plus-compare-event":
        result = compare_saved_event_run(
            args.config,
            args.event_id,
            args.run_dir,
            overwrite=args.overwrite,
        )
        print(f"scientific_acceptance={'PASS' if result.scientific_passed else 'FAIL'}")
        print(f"report={result.report_path}")
        if args.other_run_dir:
            output = args.output_root or args.run_dir
            csv_path, report_path = compare_data_mode_runs(
                args.run_dir, args.other_run_dir, output
            )
            print(f"data_mode_comparison={csv_path}")
            print(f"data_mode_report={report_path}")
    elif args.command == "alert-plus-replay":
        manifest = run_alert_plus_replay(
            args.input,
            args.config,
            args.output_root,
            go_back_n_minutes=args.go_back_n_minutes,
            overwrite=args.overwrite,
        )
        print(f"manifest={manifest}")
    elif args.command == "alert-plus-run-benchmark":
        if args.benchmark_kind == "events":
            result = run_event_benchmark(
                args.config,
                data_mode=args.data_mode,
                output_root=args.output_root,
                overwrite=args.overwrite,
                force_download=args.force,
                event_ids=tuple(args.event_ids) if args.event_ids else None,
                validation_group=args.validation_group,
                analysis_start_utc=args.start,
                analysis_end_utc_exclusive=args.end,
            )
        else:
            start = args.start or "2013-01-01T00:00:00Z"
            end = args.end or "2026-01-01T00:00:00Z"
            if args.yearly:
                result = run_yearly_continuous_benchmark(
                    args.config,
                    data_mode=args.data_mode,
                    start_year=int(start[:4]),
                    end_year_exclusive=int(end[:4]),
                    download_root=args.download_root,
                    output_root=args.output_root,
                    resume=not args.no_resume,
                    overwrite=args.overwrite,
                    force_download=args.force,
                    store_station_states=args.store_station_states,
                    episode_gap_hours=args.episode_gap_hours,
                )
                print(f"summary={result.summary_csv}")
                print(f"report={result.report_path}")
                return
            inputs = args.input
            if not inputs:
                inputs = [
                    str(path)
                    for path in download_continuous_monthly_chunks(
                        args.config,
                        data_mode=args.data_mode,
                        download_root=args.download_root,
                        start_utc=start,
                        end_utc_exclusive=end,
                        force_download=args.force,
                    )
                ]
            result = run_continuous_benchmark_from_chunks(
                args.config,
                inputs,
                args.output_root,
                analysis_start_utc=start,
                analysis_end_utc_exclusive=end,
                overwrite=args.overwrite,
                store_station_states=args.store_station_states,
                episode_gap_hours=args.episode_gap_hours,
            )
        print(f"summary={result.summary_csv}")
        print(f"report={result.report_path}")
    elif args.command == "alert-plus-live":
        status = run_live(
            args.config,
            database=args.database,
            host=args.host,
            port=args.port,
            once=args.once,
            no_http=args.no_http,
        )
        if status is not None:
            print(json.dumps(status, indent=2, default=str))
    elif args.command == "alert-plus-clean-raw":
        print(
            json.dumps(
                clean_verified_raw_responses(args.manifest, delete=args.delete),
                indent=2,
            )
        )
    elif args.command == "build-public-site":
        manifest = build_public_site(
            args.config,
            args.results_root,
            args.output,
            quiet_metrics_path=args.quiet_metrics,
        )
        print(f"manifest={manifest}")


if __name__ == "__main__":
    main()
