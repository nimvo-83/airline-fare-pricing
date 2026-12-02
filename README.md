# Analysis of Airfare Dynamics by Booking Lead Time Across Routes and Cabin Classes

Economics I coursework by Nima Ansaripour, University of Tehran, first semester of 2024–25.

How much does the relationship between booking lead time and the quoted fare vary by cabin class? This project examines the lowest advertised fares on six routes, including New York–London, New York–Reykjavík and four US domestic routes.

## Data and study design

The main dataset contains 1,416 one-way fare observations, with 354 in each of four cabin classes. The Google Flights quotes were collected on December 18, 2024, for departures at different booking horizons. Each row identifies a route, departure date and cabin class. The workbook also contains seasonal round-trip fare comparisons and flight-frequency figures. The report uses Skyscanner flight frequencies as a proxy for route popularity.

## Analysis and findings

The report plots fares against days until departure, uses one-way ANOVA to compare mean fares across groups, and fits separate linear regressions for selected cabin and route groups. It considers weekday, peak travel dates, route distance and domestic or international status alongside booking lead time.

The economy model estimates that a fare quoted on the day of departure is roughly €240 higher than one quoted 20 days before departure, holding its other predictors fixed. International first-class fares illustrate how much the pattern varies by route. Quotes to Reykjavík were nearly constant over much of the sample, while London fares showed a weekly pattern.

The one-way quotes compare different departure dates as observed on one collection date. They cannot establish how the price of a specific flight changed as departure approached. They also capture asking prices, with no direct observations of purchases or passenger demand.

## Project files

- [Course report (PDF, in Persian)](course-report.pdf) — full methods, charts, model specifications and references.
- [Fare workbook](data/fare-workbook.xlsx) — underlying tables and analysis-ready data.
- [Fare data (CSV)](data/fares.csv) — semicolon-delimited input for the Python scripts.
- [ANOVA](analysis/anova.py) and [linear regression](analysis/regression.py) — coursework scripts used interactively with pandas, SciPy and scikit-learn.

Both scripts locate the bundled CSV relative to their own location. To repeat the ANOVA example, set the variance grouping placeholder in the ANOVA script to the desired column (for example, Class Type). For a reported regression, first subset the rows to the relevant class and route specification and replace the exclusion placeholder with the predictors omitted from that model. Running the scripts unchanged does not reproduce the report tables.
