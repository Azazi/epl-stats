# EPL Stats

English Premier League table data for all teams in the period between 1888 and mid-season 2020.

## Running the application

The provided applicatiton downloads (& caches) the standings tables from [worldfootball.net](https://www.worldfootball.net). It then computes, and prints the top ten teams according to their cummulative points score.

To run the application:

* Ensure that `python 3.11.5+` is installed

* Install the `pip` requirements

```bash
pip install -r requirements.txt
```

* Run the `app.py` script

```bash

python app.py
```

For development (tests and linters), install the pinned development tools instead:

```bash
pip install -r requirements-dev.txt
python -m pytest
```

The application starts by checking the `cache` directory for copies of the data for a given season before attempting to download the data. For convenience, the complete data for seasons 1888/1889 throughout 2018/2019 are included. Partial data for the 2019/2020 season is also included. To force the application to use freshly pulled data (from [worldfootball.net](https://www.worldfootball.net)), please nuke the contents of the `cache` directory.

The ouput of the application will be similar to:

```bash
EPL HISTORICAL STANDINGS (POINTS_ADJUSTED)
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| NAME              | PLAYED | WON  | DRAW | LOST | GOALS FOR | GOALS AGAINST | POINTS | POINTS ADJUSTED |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Liverpool FC      | 4155   | 1956 | 1032 | 1167 | 6918      | 5016          | 5746   | 6900            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Arsenal FC        | 4157   | 1892 | 1068 | 1197 | 6895      | 5222          | 5637   | 6744            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Everton FC        | 4541   | 1845 | 1140 | 1556 | 7053      | 6288          | 5422   | 6675            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Manchester United | 3800   | 1819 | 935  | 1046 | 6548      | 4829          | 5435   | 6392            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Aston Villa       | 4093   | 1649 | 972  | 1472 | 6637      | 6121          | 4734   | 5919            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Manchester City   | 3643   | 1467 | 876  | 1300 | 5755      | 5244          | 4312   | 5277            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Tottenham Hotspur | 3417   | 1418 | 827  | 1172 | 5395      | 4778          | 4309   | 5081            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Chelsea FC        | 3421   | 1398 | 879  | 1144 | 5248      | 4786          | 4347   | 5073            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Newcastle United  | 3487   | 1345 | 845  | 1297 | 5226      | 5043          | 3952   | 4880            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
| Sunderland AFC    | 3340   | 1260 | 780  | 1300 | 5143      | 5121          | 3507   | 4560            |
+-------------------+--------+------+------+------+-----------+---------------+--------+-----------------+
```

## Collected stats

The stats collected by the application are:

```python
PLAYED = 'PLAYED'
WON = 'WON'
DRAW = 'DRAW'
LOST = 'LOST'
GOALS_FOR = 'GOALS FOR'
GOALS_AGAINST = 'GOALS AGAINST'
GOAL_DIFF = 'GOAL DIFFERENCE'
POINTS = 'POINTS'
POINTS_ADJUSTED = 'POINTS ADJUSTED'
```

The `POINTS ADJUSTED` stat uses a consistent formula for calculating the points by awarding **3 points for a win**, and **1 point for a draw** throughout the league's history. The three-point standard was introduced to English football in 1981, prior to which only 2 points were awarded for a win. This stat is included to account for the biases in calculation that were introduced by the standard change.

## Licensing

Semantic is licensed under the [MIT license](https://github.com/Azazi/epl-stats/blob/master/LICENSE).

## Maintaining dependencies

`requirements.txt` holds the exact runtime pins. `requirements-dev.txt` is compiled from `dev-tools.src` and holds every pin, runtime and development, for CI and contributors. Regenerate it after changing either input:

```bash
uv pip compile dev-tools.src -o requirements-dev.txt --python-version 3.11.5 --universal
```

CI runs on every pull request and every push to `master`; the `audit` job also runs weekly on its own. The `audit` job goes red whenever a new advisory is published, so do not make it a required check. When a check fails:

* `audit`: read the advisory, bump the named package in `requirements.txt`, recompile the lock, and run the tests. If no fixed version exists, record a time-boxed `--ignore-vuln` with a link to the advisory.
* `runtime`: the install or `pip check` failed, the app did not run on the runtime pins alone, or a pin differs between the two files (recompile the lock).
* `runtime-floor`: Python 3.10 installed `requirements.txt` successfully, so the Python floor has been lost.
* `test` (golden output): the application's output changed; compare the diff and decide whether it is a regression.
* A Dependabot pull request fails: read the failing job, fix the pin or close the pull request and wait for the next cycle.
