In March 2026, one in ten articles in ten big newspapers was about war, terrorism or the threat of them. That was the most since the Iraq War began in March 2003, at over three times the usual share. The Geopolitical Risk Index counts such articles, and a version from three US newspapers goes back to 1900. This dataset has both, their split into threats and acts, and figures for 44 countries.

Updated monthly from the website of its authors, Dario Caldara and Matteo Iacoviello. The latest month is November 2026.

## What stands out

- **The highest month since 1985 is October 2001**, after the 9/11 attacks, when 15% of articles counted. March 2026, the month after the United States and Israel attacked Iran, ranks sixth, just above March 2022, the month after Russia invaded Ukraine.
- **The world wars tower over everything since.** In the index that goes back to 1900, September 1939 is the peak, at nearly twice the level of March 2026. Since the end of that war, only September and October 2001 have been higher than March 2026.
- **The Cuban missile crisis was all threat.** Articles about threats in October 1962 were at their highest since 1939, while those about actual attacks and fighting were below average.
- **Some countries had their highest month since 1985 in 2026:** Venezuela and Denmark in January, Israel in March and Switzerland in June.

## Data

- `data/recent.csv`: one row per month since January 1985, from ten newspapers. Best for recent decades.
- `data/historical.csv`: one row per month since January 1900, from three US newspapers. Best for the long view.
- `data/countries.csv`: one row per country and month, with the share of articles that count towards the index and mention that country.
- `data/highest_months.csv`: the ten highest months since 1985, with a label we added for what was in the news.

An index of 100 is the average up to 2019: about 3% of articles in the recent index and 3.6% in the historical one. A reading of 200 means twice that share. `threats` covers talk of war, terrorism and military build-ups. `acts` covers wars starting or escalating, and terrorist attacks.

## Caveats

- **Don't compare a value in one index with a value in the other.** They use different sets of newspapers and different averages. Both leave out very short items when they count articles. They can also disagree: March 2026 is the highest since March 2003 in one and since October 2001 in the other.
- **It measures what newspapers write about, not how dangerous the world is.** Articles are found by word searches. Six of the ten papers are American, three British and one Canadian. The authors say the country figures "capture the U.S. perspective".
- **The newest month of the recent index is likely to rise.** Some newspapers reach the database late. Every month from March to October 2026 has been raised since it first came out: March from 297 to 330, July from 153 to 169. The historical index hardly changes.
- **Not all ten papers go back to 1985.** USA Today joins in 1987, The Daily Telegraph in 1991, The Guardian in 1992 and the Financial Times in 1996.

## Source and licence

Dario Caldara and Matteo Iacoviello, [Geopolitical Risk (GPR) Index](https://www.matteoiacoviello.com/gpr.htm), downloaded on 23 December 2026. The method is in their paper, [Measuring Geopolitical Risk](https://www.matteoiacoviello.com/gpr_files/GPR_PAPER.pdf), American Economic Review, April 2022, 112(4), pp. 1194–1225. The authors ask users to cite the paper, the website and the date of download. The file as downloaded is in [`archive/`](https://github.com/datasets/geopolitical-risk-index/tree/main/archive).

Licence: [Creative Commons Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). The [index page](https://www.matteoiacoviello.com/gpr.htm) says: "All the material in this webpage, including interactive visualizations and code, are completely open access under the Creative Commons BY license." DataHub rearranged the tables and added the news labels, and shares that work under the same licence.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/geopolitical-risk-index/blob/main/.github/workflows/update.yml) downloads the authors' file on the 5th of each month. The build stops if a month is missing, a column changes meaning or an index no longer averages 100 to 2019. To refresh by hand, run `scripts/fetch.py` and then `scripts/build.py` (Python 3, standard library only).
