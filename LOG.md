12-01-2026
Why I'm Doing This - this project teach me some of how quants work and think, and how statistical arbitrage pair-trading models were implemented.

12-01-2026
Chose four industry/sub-industry for stock data universe, hand-picked from S&P500 constituents, alphabetically
Oil, Gas & Consumable Fuels - Near identical products with very little differentiation
Semiconductors - Very little differentiation in semiconductor products
Banks - Close substituents due to near identical services in type and price
Electric Utilities - Almost exacly the same in all aspects across this group

When choosing the stocks in the bank group, i thought back to the incident in may 2023 with the regional bank collapase. Would one of those have been in my list if the situation had gone differently.
picking only from companies that we know survive into the future. This introduces some bias into the reslts we found, since the data we used was picked in hindsight.

12-02-2026
Wrote a script to download chosen ticker data, then audited this data.
Writing the script proved to be pretty simple, but when analyzing, I had to learn about several pandas and python built-ins that I hadn't used before.
Audit results: Data is relatively very clean. Start and end dates all match, and there are no NaNs in the middle of the data. Further tests proved big jumps all matched real events, and there were no stale or non-negative prices.
Decision: Data needs no cleaning. Write a function with asserts that checks the data is clean before being used in order to ensure no bad data is used in redownloads, etc.

12-02-2026
Wrote a rough data validation function. Used most of the tests that i ran manually in the audit to create the function. Now, i need to write tests and ensure it works as intended.

12-03-2026
Finalized the data validation function and added several tests. The process went as expected with little to mention.
Coded a log_returns function with tests. I ran into a problem with the order of operations in the function, where due to the fact that i removed the first row (all NaNs) BEFORE dividing by the previous days meant the old second row became the new first row and was also now full of NaNs. Flipping the order fixed this issue.
Also built a quick pipeline file, fixing I/O for the log_returns function and also giving me a build_log_returns and load_log_returns to quickly access a full returns table in any notebook.

12-05-2026
Worked with creating different plots of historical price data. Wrote a save_fig function to automatically save future plots and access them from anywhere in the repo.
Read stationarity section in "Forecasting: Principles and Practice", learning about differencing, random noise vs random walks, ACF, etc.
Worked on understanding stationarity in notebook 2. Simulated white noise and a random walk and plotted their ACFs. Then, plotted the ACFs of log prices and log returns for a singular ticker. This visually showed that prices (and log prices) are non-stationary since the ACF looks the same as a random walk and log returns are stationary (same as white noise). One difference: log returns have clumped periods of high/low volatility. This means big values tend to be clumped together, which does not happen in white noise.