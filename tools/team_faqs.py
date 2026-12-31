"""Common questions and support team for each loan officer's page, keyed like FOCUS in build.py.

Only use facts already on the site: the person's bio or title, their office, and the loan and guide pages.
Leave out licensed states, phone and email, because each page already lists them.
"""
TEAM_FAQS = {
 'sheri': [
  ('How long has Sheri Arnold worked in mortgages?', 'A little over 25 years. As a producing Area Manager, Sheri works one-on-one with her own clients and leads the team alongside co-founder [Chris Catania](/team/chris-catania/).'),
  ('What does strategic mortgage planning with Sheri involve?', 'It means choosing a loan around your longer-term goals as well as the purchase in front of you, then reviewing it every year. At the annual review we look at rates, equity and your plans, and tell you if the best move is to do nothing.'),
  ('Can Sheri help if I am self-employed?', 'Yes. Sheri works with business owners and 1099 earners across San Diego County. Lenders usually look at two years of tax returns and qualify you on income after write-offs, so it helps to talk before you file. See [self-employed borrowers](/loans/self-employed/).'),
  ('Can Sheri help me buy a second home or an investment property?', 'Yes, she frequently finances both. They have different down payment and pricing rules, so tell her from the start how you plan to use the home. See [investment property loans](/investment-property/).'),
  ('I am moving to another state. Can Sheri still handle my loan?', 'Often, yes. Sheri frequently helps clients relocate. The loan officer has to be licensed where the new home is, so check the state list on this page first.'),
 ],
 'chris': [
  ('What is Chris Catania\'s role at The Way Home Group?', 'Chris is a co-founder and Area Manager. Chris leads the team alongside [Sheri Arnold](/team/sheri-arnold/) and works directly with clients as a loan officer.'),
  ('How much do I need to put down on an investment property?', 'For a conventional loan, plan on at least 15% for a single-family home and 25% for two to four units, plus about six months of payments in reserve. See [investment property loans](/investment-property/).'),
  ('Can I use equity in my current home to buy a rental?', 'Often, yes. A cash-out refinance or a second loan can provide the down payment. It also puts your home behind the investment, so run the numbers with a vacant unit in mind.'),
  ('How do I know if refinancing is worth it?', 'Divide the closing costs by your monthly savings to get your break-even point in months. If you expect to keep the loan longer than that, it may be worth it. See [when to refinance](/guides/when-to-refinance/).'),
 ],
 'aaron': [
  ('What does an Affordable Lending Specialist do?', 'Aaron focuses on loans that make buying more reachable, such as low down payment options and assistance for first-time buyers.'),
  ('How much do I need for a down payment?', 'Less than many people expect. Eligible buyers can put down as little as 3% on some conventional loans and 3.5% with FHA. Plan for closing costs as well. See [first-time home buyers](/first-time-home-buyers/).'),
  ('Is down payment assistance available where I am buying?', 'Many states, counties and cities offer it, usually with income and price limits. Programs open, close and run out of money, so ask Aaron what is available now.'),
  ('Do I count as a first-time buyer if I owned a home before?', 'Possibly. Under many programs, a first-time buyer is anyone who has not owned a principal residence in the past three years.'),
  ('Should I choose an FHA or a conventional loan?', 'FHA is often easier to qualify for with a lower credit score. Conventional can cost less with stronger credit, because the mortgage insurance can be cancelled. See [FHA vs. conventional](/guides/fha-vs-conventional-loan/).'),
 ],
 'ashley': [
  ('What does Ashley Cox do on the team?', 'Ashley is a Loan Officer and Loan Production Partner, and works with clients on home purchases and refinancing.'),
  ('When should I talk to Ashley about buying a home?', 'Before you tour homes seriously. You will learn your real budget and what to fix first. If your credit or savings need work, start several months early.'),
  ('Do I need 20% down to buy?', 'No. Some conventional programs allow eligible buyers to put down as little as 3%. With less than 20% down on a conventional loan, you will usually pay mortgage insurance until you have enough equity. See [30-year fixed loans](/loans/30-year-fixed/).'),
  ('Will refinancing hurt my credit?', 'Expect a small, temporary dip from the credit inquiry and the new account. See [refinancing](/refinance/) for how to weigh the costs and savings.'),
 ],
 'bonita': [
  ('How much experience does Bonita Bischoff have?', 'More than 35 years in mortgage finance and real estate. Bonita has been a licensed California Real Estate Broker, a loan originator, president of a correspondent lending business and an operations manager for major correspondent lenders.'),
  ('Did Bonita serve in the military?', 'Yes. Bonita served in the United States Navy as an air traffic controller, and has been married to a Marine veteran for more than 35 years.'),
  ('Can I buy with a VA loan and no down payment?', 'Often, yes. A VA loan can require no down payment and has no monthly mortgage insurance. Most borrowers pay a one-time [VA funding fee](/guides/va-funding-fee/), and some are exempt. See [VA loans](/loans/va/).'),
  ('Can I use my VA benefit more than once?', 'Yes. You can sell and restore your entitlement, or in some cases keep the first home and use what remains to buy another home to live in. See [military and PCS moves](/military/).'),
  ('Can Bonita help with a cash-out refinance or a remodel?', 'Yes. Her work covers first homes, move-up purchases, refinances, cash-out, remodels and investment property. There is no obligation in asking a question.'),
 ],
 'cathy': [
  ('What does a Retirement Mortgage Specialist do?', 'Cathy focuses on mortgages for people in or near retirement, including reverse mortgages for homeowners 62 and older.'),
  ('How does a reverse mortgage work?', 'It turns part of your home equity into cash with no required monthly mortgage payment. Interest is added to the balance, so the amount you owe grows and your equity shrinks over time. See [reverse mortgages](/loans/reverse-mortgage/).'),
  ('Do I still own my home with a reverse mortgage?', 'Yes, you keep title. You must live in the home, maintain it, and keep paying property taxes and homeowners insurance, or the loan can become due.'),
  ('What happens to the home when I pass away?', 'The loan becomes due when the last borrower, or eligible non-borrowing spouse, passes away. Your heirs can repay it and keep the home, or sell the home and keep any equity that is left.'),
  ('Should my family join the conversation with Cathy?', 'We recommend it. A reverse mortgage affects your heirs too, and it is often a poor fit if you expect to move soon or want to leave the home debt-free.'),
 ],
 'leonard': [
  ('What does Leonard Acosta help clients with?', 'Leonard is a Sr. Mortgage Consultant who works on home purchases and refinancing, including larger loans.'),
  ('When does a mortgage become a jumbo loan?', 'When the loan is above the county\'s conforming limit. In 2027 that is $855,400 for a one-unit home in most of the country and $1,143,100 in San Diego County. The limit applies to the loan amount, not the price. See [jumbo loans](/loans/jumbo/).'),
  ('What do lenders look for on a jumbo loan?', 'Usually a strong credit history, cash reserves left after closing, full income documentation and a larger down payment. Some loans also need a second appraisal.'),
  ('Can my payment go up on a fixed-rate loan?', 'The principal-and-interest part cannot. Your total payment can still rise if property taxes, homeowners insurance or HOA dues go up. See [30-year fixed loans](/loans/30-year-fixed/).'),
 ],
 'raquel': [
  ('What does Raquel Alvarez help clients with?', 'Raquel is a Loan Officer in our Carlsbad office who works with clients on home purchases and refinancing.'),
  ('What is the first step to buying a home with Raquel?', 'A conversation about your budget, savings and credit, before you start shopping. Next comes a pre-approval, which shows sellers your finances have been reviewed. See [the steps for first-time buyers](/first-time-home-buyers/).'),
  ('What is the difference between pre-qualification and pre-approval?', 'A pre-qualification is a quick estimate based on what you tell a lender. A pre-approval is based on documents and a credit check, so sellers give it more weight. Neither is a final commitment to lend.'),
  ('How much should I save for closing costs?', 'They typically run 2% to 5% of the purchase price, on top of your down payment. See [what closing costs include](/guides/closing-costs/).'),
 ],
 'michael': [
  ('I am moving from California to Nevada. Can Michael help with both homes?', 'Yes. Michael is licensed in both states, so one person can look at the sale of your current home and the purchase of the next one together.'),
  ('What is the conforming loan limit in Las Vegas?', 'In 2027 it is $855,400 for a one-unit home in Clark County. Above that you will need a [jumbo loan](/loans/jumbo/).'),
  ('Do HOA dues affect how much I can borrow?', 'Yes. Many Las Vegas communities have HOA dues, and some have special improvement district charges. Both count toward your monthly housing payment, so get the figures before you make an offer.'),
  ('How is rental income counted when I buy an investment property?', 'Lenders usually take 75% of the market rent or lease, to allow for vacancy and repairs, then subtract the full housing payment. See [investment property loans](/investment-property/).'),
 ],
 'haley': [
  ('What does Haley Wheat help clients with?', 'Haley is a Loan Officer in our [Las Vegas office](/locations/las-vegas-nv/) who works with clients on home purchases and refinancing across Clark County.'),
  ('How long does it take to buy a home?', 'Once an offer is accepted, many purchases close in about 30 to 45 days. Finding the home is usually the longer part.'),
  ('What should I avoid between pre-approval and closing?', 'Do not open new credit cards, finance a car, or move large sums without a paper trail. Tell Haley about any job change right away.'),
  ('What should I ask about a home with an HOA?', 'Ask for the monthly dues and any special improvement district charges before you make an offer. Both count toward your housing payment and affect what you can borrow.'),
 ],
 'tommy': [
  ('What does Tommy Mangione help clients with?', 'Tommy is a Mortgage Consultant in our [Las Vegas office](/locations/las-vegas-nv/) who works with clients on home purchases and refinancing.'),
  ('Should I wait until I have 20% down?', 'Not automatically. Waiting can avoid mortgage insurance, but prices and rates can move while you save. Tommy can compare buying now with waiting. See [first-time home buyers](/first-time-home-buyers/).'),
  ('Can my down payment be a gift from family?', 'Often, yes. FHA allows gift funds from family and other approved sources with a signed gift letter. Keep proof of the transfer.'),
  ('Can I refinance with no closing costs?', 'You can avoid paying them upfront by taking a higher rate or adding them to the loan. Either way, you still pay them. See [refinancing](/refinance/).'),
 ],
 'michela': [
  ('What does Michela Griffin specialize in?', 'VA loans, relocation and reverse mortgages. Michela is based in our [Loudon office](/locations/loudon-tn/), southwest of Knoxville.'),
  ('Can I buy a home during a PCS move?', 'Yes. Start with your Certificate of Eligibility, then get pre-approved using your LES and orders. You can shop in person or by video, and may be able to close by mail. See [military and PCS moves](/military/).'),
  ('What happens to my VA loan when I get new orders?', 'You can sell, which can restore your entitlement, or rent the home out and use any remaining entitlement to buy again. The right choice depends on your equity, the rental market and whether you plan to come back.'),
  ('Can I buy in East Tennessee with a USDA loan?', 'Some addresses may be in USDA-eligible areas, where qualifying buyers can purchase with no down payment. Household income limits apply. Ask Michela to check the exact address. See [USDA loans](/loans/usda/).'),
  ('Can I use a reverse mortgage to buy a retirement home?', 'If you are 62 or older, possibly. A HECM for Purchase combines a large down payment with a reverse mortgage on the new home. See [reverse mortgages](/loans/reverse-mortgage/).'),
 ],
 'christy': [
  ('I am moving between California and Washington. Can Christy help?', 'Yes. Christy is licensed in both states and works from our [Mountlake Terrace office](/locations/mountlake-terrace-wa/), which serves Snohomish County and the greater Seattle area.'),
  ('What is the conforming loan limit in Snohomish County?', 'In 2027 it is $1,063,750 for a one-unit home, well above the national baseline of $855,400. See [2027 loan limits](/guides/conforming-loan-limits-2027/).'),
  ('How can I avoid needing a jumbo loan?', 'Two common options are a larger down payment that brings the loan under the limit, or a first mortgage at the limit paired with a second loan. Neither is always cheaper, so compare the full cost of each. See [jumbo loans](/loans/jumbo/).'),
  ('How soon can I refinance after buying?', 'It depends on the loan. Many conventional rate-and-term refinances have no long wait. Cash-out, FHA and VA refinances usually do. See [refinancing](/refinance/).'),
 ],
}

# Who works with each loan officer, from the team's own list (December 2026). Keys match the bio ids in index.html.
_VEGAS = ['kelly', 'tatiana']
PROCESSORS = ['judy', 'colleen', 'claire', 'juana', 'wyatt']
SUPPORT = {  # loan officers also get PROCESSORS, except the pages in NO_PROCESSORS
 'sheri': ['amy', 'ashley', 'josh'],
 'chris': ['natasha', 'josh'],
 'michael': _VEGAS, 'haley': _VEGAS, 'tommy': _VEGAS,
 'cathy': ['sheri', 'amy', 'ashley'],
}
NO_PROCESSORS = {'cathy', 'ashley'}   # the list names none for Cathy and has no entry for Ashley, whose page skips the section
