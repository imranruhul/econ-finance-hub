"""Scored quizzes: module id -> [question, [options], index of the right option, why]. Options are shuffled on the page."""
QUIZ = {
't-ppf': [
 ['An economy produces at a point inside its PPF. What does this show?', ['Some resources are idle or used inefficiently', 'The economy has reached its full potential output', 'The economy has better technology than before'], 0, 'Points on the frontier are efficient. Inside it, output of both goods could rise.'],
 ['Why is a PPF usually bowed outward?', ['Consumers prefer a balanced mix of both goods', 'Resources are not equally suited to every use', 'Prices rise whenever output of a good rises'], 1, 'Shifting less suitable resources raises opportunity cost.'],
 ['You could earn Tk 800 or study tonight. You study. What is the opportunity cost?', ['The price you paid for your textbooks', 'Nothing, because studying is free tonight', 'The Tk 800 that you did not earn tonight'], 2, 'Opportunity cost is the best alternative given up.']],
't-sd': [
 ['A flood destroys part of the rice crop. What happens in the rice market?', ['Price rises and quantity falls', 'Price falls and quantity rises', 'Price and quantity both rise'], 0, 'Supply shifts left along an unchanged demand curve.'],
 ['With Qd = 100 − 2P and Qs = 10 + 3P, what is the equilibrium price?', ['22', '18', '15'], 1, '100 − 2P = 10 + 3P gives 5P = 90.'],
 ['Who bears more of a tax when demand is much less elastic than supply?', ['Sellers', 'The government', 'Buyers'], 2, 'The less responsive side bears more of the tax.']],
't-el': [
 ['Price rises 10% and quantity demanded falls 4%. Demand is…', ['inelastic', 'elastic', 'unit elastic'], 0, 'The absolute elasticity is 0.4, below 1.'],
 ['Demand is elastic. What does a price cut do to total revenue?', ['Lowers it', 'Raises it', 'Leaves it unchanged'], 1, 'Quantity rises by a larger percentage than price falls.'],
 ['Two goods have a positive cross-price elasticity. They are…', ['complements', 'inferior goods', 'substitutes'], 2, 'A higher price for one raises demand for the other.']],
't-ext': [
 ['A brick kiln does not pay for its smoke. Compared with the social optimum, its output is…', ['too high', 'too low', 'just right'], 0, 'Private cost is below social cost.'],
 ['A Pigouvian tax should equal…', ['the firm\'s average profit', 'marginal external cost at the optimum', 'total cost of cleaning up'], 1, 'This makes the producer face the full social cost.'],
 ['Which is closest to a pure public good?', ['A toll road', 'A public hospital bed', 'National defence'], 2, 'It is non-rival and non-excludable.']],
't-gdp': [
 ['Is a remittance from a worker in Dubai part of Bangladesh\'s GDP?', ['No, it is a transfer from abroad', 'Yes, because a citizen earned it', 'Yes, once it has been spent'], 0, 'It enters gross national disposable income. Later spending counts only when it buys domestic output.'],
 ['C = 700, I = 250, G = 120, X = 150, M = 220. What is GDP?', ['1,440', '1,000', '1,070'], 1, '700 + 250 + 120 + 150 − 220 = 1,000.'],
 ['Nominal GDP grows 12% and the deflator 7%. Real growth is about…', ['19%', '5.9%', '4.7%'], 2, '1.12 ÷ 1.07 − 1 = 4.7%.']],
't-cpi': [
 ['The CPI goes from 120 to 129. What is the inflation rate?', ['7.5%', '9.0%', '6.98%'], 0, '9 ÷ 120 = 7.5%.'],
 ['A fixed-basket index tends to overstate the rise in living costs because…', ['wages are left out', 'households switch to cheaper goods', 'food prices are excluded'], 1, 'This is substitution bias.'],
 ['The nominal rate is 9% and expected inflation 10%. The real rate is about…', ['+1%', '19%', '−1%'], 2, '1.09 ÷ 1.10 − 1 ≈ −0.9%.']],
't-adas': [
 ['An oil price shock most directly…', ['shifts short-run supply left', 'shifts aggregate demand right', 'shifts long-run supply right'], 0, 'Higher costs reduce output at each price level.'],
 ['Stagflation means…', ['low inflation with fast growth', 'high inflation with weak output', 'falling prices with weak output'], 1, 'It is the typical result of an adverse supply shock.'],
 ['In the long run, a rise in aggregate demand mainly changes…', ['potential output', 'the natural rate of unemployment', 'the price level'], 2, 'Output returns to potential.']],
't-islm': [
 ['Government spending rises with a fixed money supply. In IS–LM…', ['output and the interest rate rise', 'output rises and the interest rate falls', 'output falls and the interest rate rises'], 0, 'IS shifts right along an upward-sloping LM.'],
 ['Crowding out is…', ['imports replacing domestic goods', 'higher rates reducing private investment', 'taxes reducing household saving'], 1, 'It makes the fiscal multiplier smaller.'],
 ['In a liquidity trap, which policy is relatively more effective?', ['Open market purchases', 'Lower reserve requirements', 'Fiscal policy'], 2, 'LM is flat, so there is little crowding out.']],
't-fis': [
 ['MPC = 0.8 with no taxes or imports. What is the spending multiplier?', ['5', '4', '1.25'], 0, '1 ÷ (1 − 0.8) = 5.'],
 ['What does a higher propensity to import do to the multiplier?', ['Raises it', 'Lowers it', 'Has no effect'], 1, 'More of each round leaks abroad.'],
 ['Which is an automatic stabiliser?', ['A new bridge project', 'A one-off tax rebate', 'A progressive income tax'], 2, 'It moves with incomes without a new decision.']],
't-mm': [
 ['The central bank raises the required reserve ratio. The money multiplier…', ['falls', 'rises', 'stays the same'], 0, 'Banks can lend a smaller share of deposits.'],
 ['Most money in a modern economy is…', ['banknotes and coins', 'bank deposits', 'gold reserves'], 1, 'Banks create deposits when they lend.'],
 ['The public decides to hold more cash. The money multiplier…', ['rises', 'stays the same', 'falls'], 2, 'Cash outside banks cannot support new lending.']],
't-debt': [
 ['r is below g and the primary balance is zero. The debt ratio…', ['falls', 'rises', 'stays constant'], 0, 'The ratio is multiplied by (1 + r)/(1 + g), which is below 1.'],
 ['The primary balance excludes…', ['development spending', 'interest payments', 'foreign grants'], 1, 'It shows the balance before interest.'],
 ['A currency depreciation raises the debt ratio most when…', ['debt is held by local banks', 'inflation is very low', 'much of the debt is in foreign currency'], 2, 'Foreign debt is worth more in local currency.']],
't-solow': [
 ['In the Solow model, a higher saving rate permanently raises…', ['the level of output per worker', 'the growth rate of output per worker', 'the rate of population growth'], 0, 'Growth is faster only during the transition.'],
 ['Long-run growth in output per worker comes from…', ['more saving', 'technological progress', 'more capital alone'], 1, 'Capital runs into diminishing returns.'],
 ['Conditional convergence predicts that poorer countries…', ['always catch up with richer ones', 'never catch up with richer ones', 'grow faster if fundamentals are similar'], 2, 'Convergence is toward each country\'s own steady state.']],
't-port': [
 ['Diversification mainly reduces…', ['asset-specific risk', 'market-wide risk', 'inflation risk'], 0, 'Systematic risk remains.'],
 ['A stock with beta 1.5 tends to…', ['move opposite to the market', 'move more than the market', 'move less than the market'], 1, 'Beta measures sensitivity to market returns.'],
 ['Combining two assets lowers risk most when their correlation is…', ['+1', '0', '−1'], 2, 'Their movements offset each other.']],
't-bond': [
 ['Market yields rise. Prices of existing fixed-rate bonds…', ['fall', 'rise', 'do not change'], 0, 'Their fixed coupons are discounted at a higher rate.'],
 ['Which bond is most sensitive to a change in yields?', ['A 1-year bond', 'A 20-year bond', 'A 91-day bill'], 1, 'Longer duration means greater sensitivity.'],
 ['An inverted yield curve means…', ['long yields are above short yields', 'all yields are equal', 'short yields are above long yields'], 2, 'It often reflects expected rate cuts.']],
't-gini': [
 ['A Gini coefficient of 0 means…', ['perfect equality', 'one person has everything', 'average income is zero'], 0, 'The Lorenz curve lies on the line of equality.'],
 ['When inequality rises, the Lorenz curve moves…', ['closer to the diagonal', 'further from the diagonal', 'above the diagonal'], 1, 'The area between them grows.'],
 ['Two countries have the same Gini. Their income distributions…', ['must be identical', 'must have the same poverty rate', 'can still differ'], 2, 'Lorenz curves can cross and give the same Gini.']],
't-ca': [
 ['Comparative advantage depends on…', ['lower opportunity cost', 'higher total output', 'a larger labour force'], 0, 'It is relative cost that matters.'],
 ['A country is less productive in every good. Can it gain from trade?', ['No, it has nothing to sell', 'Yes, by exporting where its disadvantage is smallest', 'Only if it sets tariffs first'], 1, 'Absolute disadvantage does not rule out comparative advantage.'],
 ['For both countries to gain, the terms of trade must lie…', ['above both opportunity costs', 'below both opportunity costs', 'between the two opportunity costs'], 2, 'Otherwise one side would rather produce at home.']],
't-did': [
 ['The key assumption of difference-in-differences is…', ['parallel trends', 'random assignment', 'equal starting levels'], 0, 'Without treatment, both groups would have changed alike.'],
 ['Treated group: 50 to 62. Control group: 48 to 55. The DiD estimate is…', ['12', '5', '7'], 1, '(62 − 50) − (55 − 48) = 5.'],
 ['Which check supports the design?', ['A high R-squared', 'A larger control group', 'Similar trends before treatment'], 2, 'It supports the assumption but does not prove it.']],
't-pt': [
 ['Loss aversion means that…', ['a loss hurts more than an equal gain pleases', 'people avoid every risky choice', 'people overvalue distant rewards'], 0, 'The value function is steeper for losses.'],
 ['In prospect theory, outcomes are judged against…', ['total lifetime wealth', 'a reference point', 'the market average'], 1, 'Gains and losses are relative.'],
 ['People tend to treat very small probabilities as if they were…', ['zero in every case', 'exactly accurate', 'larger than they are'], 2, 'This helps explain both lotteries and insurance.']],
't-schools': [
 ['Which school stresses weak demand as a cause of unemployment?', ['Keynesian', 'Classical', 'Austrian'], 0, 'Demand can stay below full employment.'],
 ['Which school says "inflation is always and everywhere a monetary phenomenon"?', ['Marxian', 'Monetarist', 'Keynesian'], 1, 'The phrase is Milton Friedman\'s.'],
 ['New Classical economics is best known for…', ['class conflict', 'animal spirits', 'rational expectations'], 2, 'Lucas and Sargent developed it in macroeconomics.']],
't-budcycle': [
 ['When does Bangladesh\'s fiscal year start?', ['1 July', '1 January', '1 April'], 0, 'It runs from 1 July to 30 June.'],
 ['What lets the government spend before the full budget is passed?', ['A supplementary grant', 'A vote on account', 'An audit certificate'], 1, 'Article 92 of the Constitution provides for it.'],
 ['Spending is 938 and revenue 695 (Tk thousand crore). What is the deficit?', ['1,633', '233', '243'], 2, '938 − 695 = 243, the FY2026-27 budget figure.'],
 ['Why are ceilings issued before detailed bids?', ['To force priorities within a fixed total', 'To let ministries bid without limits', 'To replace the parliamentary debate'], 0, 'This contains the common-pool pressure.'],
 ['Which article of the Constitution covers the annual financial statement?', ['Article 65', 'Article 87', 'Article 128'], 1, 'Article 128 concerns the C&AG\'s functions.']],
't-mtbf': [
 ['What does the MTMPS mainly contain?', ['Macro outlook, fiscal policy and borrowing', 'Detailed line items for each office', 'Audit findings from the previous year'], 0, 'It sets the path within which the budget is made.'],
 ['Fiscal space equals…', ['revenue minus interest', 'the envelope minus baseline spending', 'the deficit minus grants'], 1, 'It is the room for new policy.'],
 ['The MTMPS is laid before Parliament under which law?', ['Bank Company Act 1991', 'Income Tax Act 2023', 'Public Money and Budget Management Act 2009'], 2, 'Section 11 requires it.'],
 ['Revenue is 1,000, the deficit target 200 and the baseline 1,100. Fiscal space is…', ['100', '300', '−100'], 0, '1,000 + 200 − 1,100 = 100.'],
 ['What best tests the credibility of outer-year figures?', ['The number of pages in the document', 'Comparing past projections with later budgets', 'The size of the development budget'], 1, 'Large unexplained gaps mean weak credibility.']],
't-frules': [
 ['Which rule is easiest to monitor yet does not limit revenue weakness?', ['An expenditure rule', 'A structural balance rule', 'A debt rule'], 0, 'Spending is under direct control. Revenue is not covered.'],
 ['Nominal growth is 10%. Which deficit holds debt at 40% of GDP?', ['About 4.4%', 'About 3.6%', 'About 10%'], 1, '40 × 0.10 ÷ 1.10 = 3.6%.'],
 ['What is an escape clause?', ['A ban on new borrowing', 'A permanent rise in the ceiling', 'A defined condition for suspending the rule'], 2, 'A good clause also sets the way back.'],
 ['In a fiscal framework, the debt ratio usually serves as…', ['the anchor', 'the escape clause', 'the operational rule'], 0, 'A yearly rule steers policy toward it.'],
 ['Growth slows and the deficit ratio stays the same. The long-run debt ratio…', ['falls', 'rises', 'stays the same'], 1, 'd* = def × (1 + g) ÷ g increases as g falls.']],
't-revpolicy': [
 ['Tax grows 9% and nominal GDP 12%. The tax-to-GDP ratio…', ['falls', 'rises', 'stays the same'], 0, 'Buoyancy is 0.75, below 1.'],
 ['How does tax elasticity differ from buoyancy?', ['It includes new tax measures', 'It holds tax policy constant', 'It covers only income tax'], 1, 'Buoyancy includes the effect of policy changes.'],
 ['Tax expenditure is…', ['the cost of running NBR', 'tax paid by government offices', 'revenue given up through exemptions'], 2, 'It works like spending through the tax system.'],
 ['By December 2026, what had happened to the 2025 NBR separation ordinance?', ['It had lapsed with no new law passed', 'It had been passed as an Act', 'It had been fully put in place'], 0, 'It lapsed in April 2026. No bill had reached Parliament by 20 December 2026.'],
 ['The Diamond–Mirrlees result argues against taxing…', ['final consumption', 'intermediate inputs', 'personal income'], 1, 'That is one reason for VAT input credits.']],
't-debtmgt': [
 ['The usual objective of debt management is…', ['lowest cost over time at prudent risk', 'lowest interest cost this year', 'the longest possible maturity'], 0, 'Cost and risk are weighed together.'],
 ['A short average time to maturity mainly raises…', ['exchange rate risk', 'refinancing risk', 'inflation risk'], 1, 'More debt has to be renewed soon.'],
 ['40% external debt at 2% and 60% domestic at 11%, stable currency. Average cost is…', ['6.5%', '13%', '7.4%'], 2, '0.4 × 2 + 0.6 × 11 = 7.4%.'],
 ['Gross financing needs equal…', ['the deficit plus debt falling due', 'the deficit minus interest', 'total debt outstanding'], 0, 'Maturing debt must be refinanced too.'],
 ['Which body publishes Bangladesh\'s MTDS?', ['The Planning Commission', 'The Finance Division', 'The C&AG'], 1, 'Its Treasury and Debt Management Wing prepares it.']],
't-pfm': [
 ['What does a Treasury Single Account improve?', ['Visibility and control of cash', 'The tax-to-GDP ratio', 'The size of the budget'], 0, 'It cuts idle balances in scattered accounts.'],
 ['Who examines C&AG reports in Parliament?', ['The Cabinet Committee on Purchase', 'The Public Accounts Committee', 'The Planning Commission'], 1, 'It can call officials and direct corrections.'],
 ['Outturns were 93%, 96% and 90% of budget. The PEFA PI-1 score is…', ['A', 'C', 'B'], 2, 'All three years are within 90–110%, but only one is within 95–105%.'],
 ['iBAS++ is…', ['the budget and accounting system', 'a tax return portal', 'a bond auction platform'], 0, 'Integrated Budget and Accounting System.'],
 ['"Isomorphic mimicry" describes…', ['copying another office\'s budget', 'adopting the form of good practice without the function', 'using one format for all ministries'], 1, 'Results matter more than appearances.']],
't-soe': [
 ['A guarantee of 1,000 has 10% default probability and 40% recovery. Expected cost is…', ['60', '100', '40'], 0, '0.10 × 0.60 × 1,000 = 60.'],
 ['The soft budget constraint means managers expect…', ['stricter audits', 'to be rescued', 'higher taxes'], 1, 'The expectation weakens cost control.'],
 ['A policy task done by an SOE at a loss and outside the budget is…', ['a capital grant', 'a primary deficit', 'a quasi-fiscal activity'], 2, 'It hides a public cost.'],
 ['Which criterion has the highest weight for SOEs in the evaluation guideline?', ['Financial', 'Operational efficiency', 'Corporate governance practices'], 0, 'Financial has 30. The others have 25, 25 and 20.'],
 ['A weighted score of 71.5 is graded…', ['Very good', 'Good', 'Fair'], 1, 'Good covers 71 to 80.']],
't-finsec': [
 ['Capital 9, risk-weighted assets 120. What is CRAR?', ['7.5%', '13.3%', '9%'], 0, '9 ÷ 120 = 7.5%.'],
 ['Which body is the resolution authority for banks in Bangladesh?', ['BSEC', 'Bangladesh Bank', 'IDRA'], 1, 'It also licenses and supervises banks.'],
 ['Under the Deposit Protection Act 2026, cover per depositor is up to…', ['Tk 100,000', 'Tk 500,000', 'Tk 200,000'], 2, 'The earlier limit was Tk 100,000.'],
 ['Why can deposit insurance raise risk-taking?', ['Insured depositors watch banks less closely', 'Banks no longer need any capital', 'Insurance raises loan interest rates'], 0, 'This is moral hazard, so supervision is needed too.'],
 ['Macroprudential policy aims to protect…', ['one bank\'s shareholders', 'the financial system as a whole', 'exporters\' profits'], 1, 'It looks at risks across institutions.']],
}
