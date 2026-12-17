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

12-06-2026
Learned about the ADF test to determine stationarity. It has the null hypothesis: The series has a unit root (non-stationary), and alternative hypothesis: The series is stationary. If p < 0.05, we reject the null hypothesis (and so the series is likely stationary).

12-08-2026
Spent yesterday and today working on the final exercise of the week. I first conducted a learning experiment by simulating two random walks and performing a linear regression on each other, repeated for 1000 runs. I analyzed the results, mainly the mean r^2, the standard deviation of the t-values, and the p-value rejection rate. This taught me that regressing price on price gives you impressive-looking stats (seem to be pairlike) but are actually nonsense. 
I think I spent too much time on this, as I was trying to make clean and nice-looking code and also create functions to put in src to automate the process, when in reality I probably will not need them again and ended up loosing more time than I'll gain in the future. In following experiments, I will focus more on learning the lesson than on coding perfectly.

12-10-2026
Studied cointegration and its properties. This gave me a deeper look into how pairs trading actually works: find a pair of price series for which a linear combination of their (log) returns is stationary. I also learned about the Engle-Granger test for cointegration, who's null hypothesis is that the given pair is not cointegrated.

12-14-2026
Completed an in-depth exploration of cointegration and how to test for it over the past 3 days. Learned about how the coint test actually works by running one "by hand" with linear regression and the ADF test. What was surprising was that the test statistics didn't match up when doing it by hndand using the coint function, which I later learned was because the built-in test accounts for certain biases present in the process. I also explored the concept of half-life and what it tells us about the feasibility of trading a pair, as well as exploring rolling z-scores and understanding what they tell us about cointegration + how pairs trading can go wrong

12-17-2026
Completing reading on the basics of backtesting and how to avoid common pitfalls that inflate results. With this and the results from last week's exploration, I solidified several choices to start building: selected the first pair DUK and SO, chose a rolling window of 150 days to find rolling mean/z-scores for the pair, among others. Before starting the backtest, I've made some predictions: likely not a super incredible-looking Sharpe ratio due to the nature of the strategy and the conditions of the data used (pandemic economy, unusual conditions). I would also guess the number of trades is not too high, with 2 or 3 a year, due to the 75-day half-life i found analyzing this pair last week.

After testing the same DUK SO pair with new concern for lookahead bias (picked a formation window and tested for cointegration), I found that the coint test p-value is 0.15 using 2016-2020 as a formation period, meaning this pair does not pass and shouldn't be traded in this backtest. I was suprised by how much of a difference accounting for lookahead bias made in the test statistics, since regressing on the full sample had given me an acceptable p and half-life while the adjusted test was not even close. After this I picked a new pair: WEC and ES, another pair of similar utility companies that should theoretically move similarly. Following the same tests, WEC and ES gave a p-value of ~ 0.02 and half-life of ~ 23 days. This makes me think the sharpe ratio and number of trades will be higher than it would have been in the backtest of the other pair. 