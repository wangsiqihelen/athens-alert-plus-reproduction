# Contributing

Scientific review is welcome, especially event-level checks of station values,
thresholds, missing data and Alert times.

Before proposing a change:

1. identify the event, data mode, run ID and configuration hash;
2. separate paper specification, implementation, archived-data and scientific
   interpretation issues;
3. do not tune Table A2 parameters to make one event pass;
4. keep canonical, legacy, `ori` and `revori` results separate;
5. run `python -m pytest` and `mkdocs build --strict`.

Changes to the frozen 2014 baseline must be justified as corrections to the
published method. Experimental improvements belong in a new named algorithm
mode and must be compared against canonical output.

Do not commit raw NMDB responses, Parquet archives, SQLite databases or other
large data files. Follow NMDB and individual provider attribution requirements.
