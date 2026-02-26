# Summary of Demand
    - Fetch key macroeconmic news on Bangladesh in the past seven days from websites

# Steps
    - scrap from the websites that I provide
    - keep the title and the link to the new articles posted in the past 7 days
    - read/analyze/categorize the articles (could be html webpages or pdf files), and generate a one-line summary for each article
    - categorize the articles 
    - generate a report of the categorized title, one-line summary, and link in a html file and a md file

# Websites to be scrapped
    - https://thefinancialexpress.com.bd/page/economy/bangladesh
        - This is the main website where I explore Bangladesh macroeconomic news
    - https://www.bb.org.bd/en/index.php/monetaryactivity/mpc_resolution
        - This is where all the monetary policy decisions are 
    - https://www.imf.org/en/countries/bgd
        - In the bottom of this page, there is a column called "see all documents", where recent news on IMF's assessment on Bangladesh economy is listed
    - https://www.bb.org.bd/en/index.php/monetaryactivity/monetarypolicy
        - The main part of this page lists the Monetary Policy Statements (the links to the PDF file is attached to "[English]" following the titles (such as "MPS (January-June, 2026)"))

# Categories
    - GDP growth
    - Real economic development 
        - covering industrial production, manufacturing production, consumption, retail sales, employment
    - Inflation
        - CPI inflation
        - PPI inflation
    - Monetary and banking
        - monetary policies (policy rates, interest rate corridors)
        - banking regulations
        - interbank markets
    - Public finance
        - fiscal policies
        - fiscal budgets
        - government debt
        - infrastructure projects
        - treasury bonds and yields
    - International trade
        - exports and imports
        - trade negotiation
    - Foreign exchange and balance of payments
        - Taka exchange rate
        - Foreign exchange management policies
        - Foreign exchange reserves
        - current account and financial account
    - Others
        - News that cannot fit the above categories