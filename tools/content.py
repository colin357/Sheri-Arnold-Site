"""Page copy for build.py. Body text uses a tiny markdown: blank-line paragraphs,
'- ' lists, '| a | b |' tables (first row is the header) and [text](url) links."""

# Official sources, cited by key at the foot of each page. Re-check yearly figures every December.
SRC = {
 'fhfa': ('FHFA: Conforming loan limit values', 'https://www.fhfa.gov/data/conforming-loan-limit'),
 'fha27': ('HUD: FHA announces 2027 loan limits', 'https://www.hud.gov/news/hud-no-26-103'),
 'fhadown': ('Experian: FHA loan down payment requirements', 'https://www.experian.com/blogs/ask-experian/fha-loan-down-payment-requirements/'),
 'fhamip': ('Bankrate: FHA loan down payment and mortgage insurance', 'https://bankrate.com/mortgages/fha-loan-down-payment'),
 'vafee': ('VA: Funding fee and closing costs', 'https://www.va.gov/housing-assistance/home-loans/funding-fee-and-closing-costs/'),
 'valimit': ('VA: Home loan entitlement and limits', 'https://www.va.gov/housing-assistance/home-loans/loan-limits/'),
 'vaelig': ('VA: Eligibility for VA home loan programs', 'https://www.va.gov/housing-assistance/home-loans/eligibility/'),
 'irrrl': ('VA: Interest rate reduction refinance loan', 'https://www.va.gov/housing-assistance/home-loans/loan-types/interest-rate-reduction-loan/'),
 'vaocc': ('VA: Loan requirements, including occupancy', 'https://www.benefits.va.gov/HOMELOANS/training/lender-webinar/documents/lesson2-va-loan-requirements.pdf'),
 'usda': ('USDA: Single Family Housing Guaranteed Loan Program overview, January 2026', 'https://www.rd.usda.gov/media/file/download/usda-rd-sfh-guarantee-loan-program-101-jan-2026.pdf'),
 '203k': ('HUD: 203(k) rehabilitation mortgage insurance', 'https://www.hud.gov/hud-partners/single-family-203k'),
 'hecm': ('CFPB: Can anyone take out a reverse mortgage loan?', 'https://www.consumerfinance.gov/ask-cfpb/can-anyone-take-out-a-reverse-mortgage-loan-en-227/'),
 'hecmr': ('CFPB: Reverse mortgage rights and responsibilities', 'https://files.consumerfinance.gov/f/documents/cfpb_reverse_mortgage_rights_responsibilities.pdf'),
 'closing': ('CFPB: Determine your down payment', 'https://www.consumerfinance.gov/owning-a-home/prepare/determine-your-down-payment/'),
 'cd': ('CFPB: When do I get a Closing Disclosure?', 'https://www.consumerfinance.gov/ask-cfpb/when-do-i-get-a-closing-disclosure-en-179/'),
 'toolkit': ('CFPB: Your home loan toolkit', 'https://files.consumerfinance.gov/f/documents/cfpb_your-home-loan-toolkit.pdf'),
 'pmi': ('CFPB: Homeowners Protection Act (PMI cancellation)', 'https://files.consumerfinance.gov/f/documents/102012_cfpb_homeowners-protection-act-hpa-pmi-cancellation-act_procedures.pdf'),
 'resc': ('CFPB: Right of rescission on a refinance', 'https://www.consumerfinance.gov/ask-cfpb/can-i-change-my-mind-after-i-sign-the-loan-closing-documents-for-my-second-mortgage-or-refinance-what-is-the-right-of-rescission-en-187/'),
 'fnma': ('Fannie Mae: Eligibility matrix', 'https://singlefamily.fanniemae.com/media/47926/display'),
 'fnmares': ('Fannie Mae: Minimum reserve requirements', 'https://selling-guide.fanniemae.com/sel/b3-4.1-01/minimum-reserve-requirements'),
 'fnmarent': ('Fannie Mae: Rental income', 'https://guide-selling.fanniemae.com/sel/b3-3.8-02/rental-income-subject-property'),
 'fwotc': ('Fairway: Construction loans', 'https://www.fairway.com/mortgage-loan-products/construction-loans'),
 'fwdscr': ('Fairway: Home Investor Advantage (DSCR loans)', 'https://www.fairway.com/mortgage-loan-products/dscr-loan'),
 'fwbank': ('Fairway: Bank statement loans', 'https://www.fairway.com/mortgage-loan-products/bank-statement-loan'),
 'fwnonqm': ('Fairway: Non-QM lending announcement, July 2026', 'https://www.fairway.com/press-release/fairway-home-mortgage-expands-access-to-homeownership-with-best-in-class-non-qm-lending-solutions'),
 'qm': ('CFPB: What is a Qualified Mortgage?', 'https://www.consumerfinance.gov/ask-cfpb/what-is-a-qualified-mortgage-en-1789/'),
 'nmls': ('NMLS Consumer Access: Fairway, NMLS #2289', 'https://www.nmlsconsumeraccess.org/EntityDetails.aspx/COMPANY/2289'),
}

VA_NOTE = 'The Way Home Group and Fairway are not affiliated with, or endorsed by, the U.S. Department of Veterans Affairs or any government agency.'
FHA_NOTE = 'The Way Home Group and Fairway are not affiliated with, or endorsed by, HUD, FHA or any government agency.'
USDA_NOTE = 'The Way Home Group and Fairway are not affiliated with, or endorsed by, the USDA or any government agency.'
HECM_NOTE = 'Fairway is not affiliated with any government agencies. These materials are not from HUD or FHA and were not approved by HUD or a government agency. Reverse mortgage borrowers are required to obtain an eligibility certificate by receiving counseling sessions with a HUD-approved agency. Youngest borrower must be at least 62 years old. Your monthly reverse mortgage advances may affect your eligibility for some other programs. At the conclusion of the term of the reverse mortgage loan contract, some or all of the equity in the property that is the subject of the reverse mortgage no longer belongs to you and you may need to sell or transfer the property to repay the proceeds of the reverse mortgage with interest from your assets. We will charge an origination fee, a mortgage insurance premium, closing costs or servicing fees for the reverse mortgage, all or any of which we will add to the balance of the reverse mortgage loan. The balance of the reverse mortgage loan grows over time and interest will be charged on the outstanding loan balance. You retain title to the property that is the subject of the reverse mortgage until you sell or transfer the property and you are therefore responsible for paying property taxes, insurance, and maintenance and related taxes. Failing to pay these amounts may cause the reverse mortgage loan to become due immediately and may subject the property to a tax lien or other encumbrance or to possible foreclosure. Interest on reverse mortgage is not deductible to your income tax return until you repay all or part of the reverse mortgage loan. This is not an offer to enter into an agreement. Not all customers will qualify. Information, rates and programs are subject to change without notice. All products are subject to credit and property approval. Other restrictions and limitations may apply. Equal Housing Opportunity.'

# url -> page. goal preselects the first step of the apply flow. los are featured loan officers.
PROGRAM_NOTE = 'Product availability varies by state and situation. All loans are subject to credit approval and collateral review. Program terms can change without notice.'
NONQM = '''A Qualified Mortgage meets federal standards on loan features, fees and how income is verified. Non-QM loans fall outside those standards. They are still fully underwritten, and the lender still has to see that you can repay. Terms and pricing can differ from a standard loan, so compare the full cost.'''

PAGES = {}
def page(url, **k): PAGES[url] = k

# ------------------------------------------------------------------ loan programs
page('/loans/30-year-fixed/', kind='loan', name='30-Year Fixed', goal='next', los='sheri chris leonard',
 title='30-Year Fixed Mortgage: How It Works and Who It Fits', h1='30-year fixed mortgage',
 desc='How a 30-year fixed-rate mortgage works, how it compares with a 15-year loan, down payment options, PMI rules and 2027 conforming loan limits.',
 answer='A 30-year fixed mortgage keeps the same interest rate and the same principal-and-interest payment for 360 months. It usually has the lowest monthly payment of the common fixed terms, in exchange for more total interest over the life of the loan.',
 facts=[('Rate','Fixed for all 30 years'),('Best for','Buyers who want a predictable budget and expect to stay put'),('Conventional down payment','As low as 3% for eligible buyers'),('2027 baseline loan limit','$855,400 for one unit in most counties')],
 body=[('How does a 30-year fixed mortgage work?','''Each payment covers interest first, then principal. Early on, most of the payment is interest. Over time the balance shifts, and more of each payment reduces what you owe.

The rate and the principal-and-interest amount never change. Your total payment still can, because property taxes and homeowners insurance are usually collected with it and both can go up.'''),
 ('Who is a 30-year fixed a good fit for?','''- Buyers who plan to stay for many years
- First-time buyers who want room in the monthly budget
- Investors who care about monthly cash flow
- Anyone who wants the option to pay extra in good months without being required to'''),
 ('30-year fixed vs. 15-year fixed vs. adjustable','''| | 30-year fixed | 15-year fixed | Adjustable-rate |
| Rate | Never changes | Never changes | Fixed at first, then adjusts |
| Monthly payment | Lower | Higher | Often lower at the start |
| Total interest | Highest of the fixed options | Much lower | Depends on future rates |
| Works well when | You want stability | Income is strong and you want to be debt-free sooner | You expect to move or refinance |

See the [15-year fixed](/loans/15-year-fixed/) and [adjustable-rate](/loans/adjustable-rate/) pages, or our guide to [fixed vs. adjustable rates](/guides/fixed-vs-adjustable-rate-mortgage/).'''),
 ('Do I need 20% down?','''No. Some conventional programs allow eligible buyers to put down as little as 3%. With less than 20% down on a conventional loan, you will usually pay private mortgage insurance (PMI).

PMI is not permanent. You can ask your servicer in writing to cancel it once the balance reaches 80% of the home's original value, and it generally ends automatically at 78% if you are current.''')],
 faq=[('Can I pay off a 30-year mortgage early?','In most cases, yes. You can make extra principal payments, or refinance to a shorter term later. Ask your loan officer to confirm that your specific loan has no prepayment penalty.'),
 ('Can my payment go up on a fixed-rate loan?','The principal-and-interest part cannot. The total can rise if your property taxes, homeowners insurance or HOA dues increase.'),
 ('Is a 30-year fixed the same as a conventional loan?','No. "30-year fixed" describes the term and rate. FHA, VA, USDA and conventional loans can all be 30-year fixed mortgages.')],
 src='fhfa fnma pmi')

page('/loans/15-year-fixed/', kind='loan', name='15-Year Fixed', goal='refi', los='sheri chris leonard',
 title='15-Year Fixed Mortgage: Payment, Savings and Trade-Offs', h1='15-year fixed mortgage',
 desc='When a 15-year fixed mortgage makes sense, how it compares with a 30-year loan, and what to check before you commit to the higher payment.',
 answer='A 15-year fixed mortgage pays off your home in half the time of a 30-year loan. The rate is typically lower and the total interest is far less, but the required monthly payment is noticeably higher because you repay the balance in 180 payments instead of 360.',
 facts=[('Rate','Fixed for all 15 years'),('Best for','Homeowners with room in the budget who want to own outright sooner'),('Common use','Refinancing after income has grown'),('Main trade-off','A higher required payment every month')],
 body=[('When does a 15-year mortgage make sense?','''- Your income has grown since you bought
- You want the house paid off by a date that matters, such as retirement or a child starting college
- You already have an emergency fund and are on track with retirement savings
- You are refinancing and do not want to restart a 30-year clock'''),
 ('What should I check before choosing 15 years?','''The higher payment is required, not optional. Before committing, test it against a bad month, not a good one.

- Would you still have several months of expenses in reserve after closing?
- Is other, more expensive debt already paid down?
- Would you be giving up an employer retirement match to afford it?

Use the [mortgage calculator](/mortgage-calculator/) to compare both terms with your own numbers.'''),
 ('Is it better to take a 30-year loan and pay extra?','''It depends on what you value. A 15-year loan usually has a lower rate and builds in the discipline. A 30-year loan with extra payments costs more in interest, but lets you drop back to the lower payment if money gets tight.

We can price both side by side so you can see the real difference.''')],
 faq=[('Is the rate on a 15-year mortgage lower?','Typically yes, although the gap changes with the market and with your credit, equity and loan size.'),
 ('Can I refinance from a 30-year to a 15-year loan?','Yes, if you qualify for the new payment. It is one of the most common reasons to refinance when income has grown.'),
 ('Can I buy a first home with a 15-year mortgage?','Yes. You just need to qualify for the higher payment, which may reduce the price you can afford.')],
 src='toolkit')

page('/loans/adjustable-rate/', kind='loan', name='Adjustable-Rate', goal='next', los='sheri chris leonard',
 title='Adjustable-Rate Mortgage (ARM): How It Works, Caps and Risks', h1='Adjustable-rate mortgage (ARM)',
 desc='How adjustable-rate mortgages work, what a 5/6 or 7/6 ARM means, how rate caps limit increases, and when an ARM is worth considering.',
 answer='An adjustable-rate mortgage has a fixed rate for an introductory period, often 5, 7 or 10 years, and then adjusts at set intervals. It can make sense when you expect to sell, relocate or refinance before the fixed period ends. The risk is that your payment can rise if you stay longer.',
 facts=[('Rate','Fixed first, then adjusts'),('Common structures','5/6, 7/6 and 10/6'),('Best for','A known time frame, such as a relocation'),('Main risk','A higher payment after the fixed period')],
 body=[('What does a 5/6 or 7/6 ARM mean?','''The first number is how many years the rate stays fixed. The second is how often it can change after that, in months. A 7/6 ARM is fixed for seven years, then can adjust every six months.

After the fixed period, the new rate is an index, such as SOFR, plus a margin set in your loan documents.'''),
 ('How do rate caps protect me?','''Caps limit how far the rate can move. Every ARM has its own, and they are listed on your Loan Estimate.

| Cap | What it limits |
| Initial cap | The first change after the fixed period |
| Periodic cap | Each change after that |
| Lifetime cap | The total increase over the life of the loan |

Always ask for the highest payment the loan could ever reach. If that number would put you in trouble, the loan is not a fit.'''),
 ('When is an ARM worth considering?','''- You expect to move within a known window, such as a job assignment
- You plan to sell another property and pay the loan down
- The starting rate is low enough to matter, and you could still afford the capped payment

Counting on a refinance is a plan, not a guarantee. Rates, home values and your own income can all change.''')],
 faq=[('Can an ARM rate go down?','Yes, if the index falls, although many ARMs have a floor. Your loan documents list it.'),
 ('Can I refinance out of an ARM?','Yes, if you qualify at that time. It is not guaranteed, so make sure you could also manage the adjusted payment.'),
 ('Is an ARM a good idea for a first-time buyer?','It can be if you have a clear time frame. Many first-time buyers prefer a fixed rate because the payment is easier to plan around.')],
 src='toolkit')

page('/loans/va/', kind='loan', name='VA Loans', goal='va', los='michela bonita sheri',
 title='VA Loans: Eligibility, Zero Down and 2027 Limits', h1='VA home loans',
 desc='Who qualifies for a VA home loan, how zero down and entitlement work, funding fee rates and exemptions, and how to use a VA loan more than once.',
 answer='A VA loan is a mortgage backed by the Department of Veterans Affairs for eligible veterans, active-duty service members, certain Guard and Reserve members and some surviving spouses. It can require no down payment and has no monthly mortgage insurance. Most borrowers pay a one-time VA funding fee.',
 facts=[('Down payment','None required for most borrowers with full entitlement'),('Monthly mortgage insurance','None'),('Funding fee','2.15% on first use with less than 5% down'),('Loan limit','None with full entitlement'),('Occupancy','Must be your home, not a pure rental')],
 body=[('Who is eligible for a VA loan?','''Eligibility depends on when and how long you served, and on your discharge. Groups that may qualify include:

- Veterans who meet minimum service requirements
- Active-duty service members
- National Guard and Reserve members who meet service requirements
- Surviving spouses in certain situations, including some who receive Dependency and Indemnity Compensation

Your Certificate of Eligibility (COE) confirms it. You can request one through VA, and your loan officer can usually help you get it.'''),
 ('How much is the VA funding fee?','''The fee is a percentage of the loan amount, and you can finance it.

| Down payment | First use | After first use |
| Less than 5% | 2.15% | 3.3% |
| 5% to under 10% | 1.5% | 1.5% |
| 10% or more | 1.25% | 1.25% |

Many borrowers owe nothing, including those receiving VA compensation for a service-connected disability. See [who is exempt from the VA funding fee](/guides/va-funding-fee/).'''),
 ('Is there a VA loan limit?','''Not if you have full entitlement. VA does not cap the amount you can borrow, but you still have to qualify and the appraisal has to support the price.

If part of your entitlement is tied up in another VA loan, county limits matter. The 2027 baseline is $855,400, and it is higher in some areas: $1,143,100 in San Diego County and $1,063,750 in Snohomish County.'''),
 ('Can I use a VA loan more than once?','''Yes. The benefit is reusable. You can sell and restore your entitlement, or in some cases keep the first home and use remaining entitlement to buy another home to live in.

That matters for military families. A home bought at one duty station can sometimes be kept when orders move you to the next. Read more about [military and PCS moves](/military/).'''),
 ('What is a VA IRRRL?','''An Interest Rate Reduction Refinance Loan, or streamline refinance, replaces an existing VA loan with a new one. You must certify that you live in, or used to live in, the home. The funding fee is 0.5%.''')],
 faq=[('Can I buy a multi-unit property with a VA loan?','Yes. A VA loan can be used for a property with up to four units, as long as you live in one of them.'),
 ('Can my spouse meet the occupancy requirement?','Often, yes. If you are on active duty and cannot live in the home, your spouse living there can generally satisfy it.'),
 ('What credit score do I need for a VA loan?','VA does not set a minimum score. Lenders set their own standards, so ask a loan officer to review your full picture.'),
 ('Do VA loans take longer to close?','Not necessarily. Having your COE, income documents and bank statements ready early makes the biggest difference.')],
 src='vaelig vafee valimit irrrl vaocc fhfa', note=VA_NOTE)

page('/loans/fha/', kind='loan', name='FHA Loans', goal='first', los='aaron sheri raquel',
 title='FHA Loans: Down Payment, Credit Score and 2027 Limits', h1='FHA loans',
 desc='FHA loan requirements explained: 3.5% down with a 580 score, mortgage insurance costs and how long they last, 2027 loan limits and who FHA fits best.',
 answer='An FHA loan is a mortgage insured by the Federal Housing Administration. FHA allows a down payment as low as 3.5% with a credit score of 580 or higher, or 10% down with a score from 500 to 579. In exchange you pay mortgage insurance. Individual lenders can set higher minimums.',
 facts=[('Minimum down payment','3.5% with a 580+ score'),('Upfront mortgage insurance','1.75% of the loan, usually financed'),('2027 limit, most areas','$556,010 for one unit'),('2027 limit, high-cost ceiling','$1,283,100 for one unit'),('Occupancy','Primary residence')],
 body=[('Who is an FHA loan good for?','''- First-time buyers with a smaller down payment
- Buyers rebuilding credit
- Buyers whose down payment is coming from a family gift
- Buyers of a two- to four-unit home who will live in one unit

You do not have to be a first-time buyer.'''),
 ('How does FHA mortgage insurance work?','''There are two parts: an upfront premium of 1.75% of the loan amount, which most people finance, and an annual premium paid monthly.

| Down payment | How long the annual premium lasts |
| Less than 10% | For the life of the loan |
| 10% or more | 11 years |

Many homeowners later refinance into a conventional loan to remove it, once their credit and equity allow.'''),
 ('What are the 2027 FHA loan limits?','''For case numbers assigned on or after January 1, 2027, the one-unit limit is $556,010 in lower-cost areas and up to $1,283,100 in high-cost areas. Your county sets the exact number, so ask us or check HUD's limit lookup before you shop.'''),
 ('FHA or conventional?','''FHA is often easier to qualify for with a lower credit score. Conventional can cost less with stronger credit because the mortgage insurance can be cancelled. Our [FHA vs. conventional guide](/guides/fha-vs-conventional-loan/) compares them line by line.''')],
 faq=[('Can I get an FHA loan with a 580 credit score?','FHA rules allow 3.5% down at 580. Many lenders require a higher score, so ask what applies to your file.'),
 ('Can my down payment be a gift?','Yes. FHA allows gift funds from family and other approved sources, with a signed gift letter.'),
 ('Can I have two FHA loans?','Usually only one at a time, with limited exceptions such as certain job relocations.')],
 src='fhadown fhamip fha27', note=FHA_NOTE)

page('/loans/jumbo/', kind='loan', name='Jumbo Loans', goal='next', los='sheri chris leonard',
 title='Jumbo Loans: 2027 Limits in San Diego County and Beyond', h1='Jumbo loans',
 desc='What counts as a jumbo loan in 2027, the limits for San Diego, Clark, Snohomish and Loudon counties, and what lenders look for on larger loans.',
 answer='A jumbo loan is a mortgage larger than the conforming loan limit for its county. In 2027 that means above $855,400 for a one-unit home in most of the country, and above $1,143,100 in San Diego County. Lenders usually look for stronger credit, more reserves and a larger down payment.',
 facts=[('San Diego County, CA','Above $1,143,100'),('Clark County, NV','Above $855,400'),('Snohomish County, WA','Above $1,063,750'),('Loudon County, TN','Above $855,400')],
 body=[('What makes a loan jumbo?','''Fannie Mae and Freddie Mac can only buy loans up to the limit set each year by the Federal Housing Finance Agency (FHFA). Anything larger is jumbo, and each lender or investor sets its own rules.

The limit applies to the loan, not the price. On a $1,400,000 home in Carlsbad, a buyer with $300,000 down would borrow $1,100,000, which is under San Diego County's 2027 limit.'''),
 ('What is a high-balance loan?','''In higher-cost counties there is a middle tier. In San Diego County, a one-unit loan above $855,400 and up to $1,143,100 is still conforming, but is often called high-balance. Pricing and rules can differ from a standard conforming loan.

See [2027 conforming loan limits](/guides/conforming-loan-limits-2027/) for two- to four-unit figures.'''),
 ('What do lenders look for on a jumbo loan?','''- A strong credit history
- Cash reserves left after closing, often measured in months of payments
- Full income documentation, especially for self-employed borrowers
- A larger down payment than many conforming programs
- Sometimes a second appraisal'''),
 ('How can I avoid needing a jumbo loan?','''Two common options are a larger down payment that brings the loan under the limit, or a first mortgage at the limit paired with a second loan. Neither is always cheaper. We will compare the full cost of each.''')],
 faq=[('Are jumbo rates higher than conforming rates?','Not always. Jumbo pricing depends on the investor and the market, and is sometimes lower. Compare both on the same day.'),
 ('Can I get a jumbo loan with 10% down?','Some programs allow it for well-qualified borrowers. Availability changes, so ask for current options.'),
 ('Can a VA loan be used above the conforming limit?','Yes, with full entitlement. VA does not cap the loan amount, though you still have to qualify.')],
 src='fhfa valimit')

page('/loans/usda/', kind='loan', name='USDA Loans', goal='first', los='michela aaron sheri',
 title='USDA Loans: Zero Down, Eligible Areas and Fees', h1='USDA loans',
 desc='How USDA guaranteed home loans work: no down payment, eligible rural and suburban areas, household income limits, and the 1% and 0.35% fees.',
 answer='A USDA guaranteed loan lets qualifying buyers purchase a primary home with no down payment in eligible rural and some suburban areas. Household income must be within the local limit. The program charges a 1% upfront guarantee fee and a 0.35% annual fee, based on USDA\'s 2026 program overview.',
 facts=[('Down payment','None required'),('Upfront guarantee fee','1% of the loan, can be financed'),('Annual fee','0.35%'),('Property','Primary home in an eligible area'),('Income','Household limit varies by county and family size')],
 body=[('What areas are eligible for a USDA loan?','''More than people expect. Eligible areas include small towns and the outer edges of some metro areas, not only farmland. The property address decides it, so check the exact address before you make an offer.

We can look it up for you while you are shopping.'''),
 ('Who qualifies?','''- Your household income is within the limit for the county and family size
- The home will be your primary residence
- You can show stable income and an acceptable credit history

The limit counts the income of adults in the household, not only the people on the loan. That surprises many buyers.'''),
 ('What does a USDA loan cost?','''The guarantee fee is 1% of the loan amount and can be added to the loan. The annual fee is 0.35% of the balance, collected monthly, and lasts for the life of the loan. USDA can change both each fiscal year, which starts October 1.'''),
 ('USDA vs. FHA vs. VA','''| | USDA | FHA | VA |
| Minimum down payment | None | 3.5% | None for most borrowers |
| Location rules | Eligible areas only | None | None |
| Income limit | Yes | No | No |
| Military service needed | No | No | Yes |

Compare the [FHA](/loans/fha/) and [VA](/loans/va/) pages.''')],
 faq=[('Is a USDA loan only for farms?','No. The program is for homes to live in, and income-producing farms generally do not qualify.'),
 ('Do I have to be a first-time buyer?','No, although there are rules about owning another suitable home.'),
 ('Can I use a USDA loan in San Diego County?','Coastal cities are generally not eligible. Some rural inland areas may be. The only reliable answer comes from checking the specific address.')],
 src='usda', note=USDA_NOTE)

page('/loans/renovation-203k/', kind='loan', name='Renovation (203k)', goal='next', los='sheri aaron michael',
 title='FHA 203(k) Renovation Loans: Limited vs. Standard', h1='FHA 203(k) renovation loans',
 desc='Finance the purchase and the repairs with one loan. How limited and standard FHA 203(k) loans differ, what work qualifies and how the process runs.',
 answer='An FHA 203(k) loan combines the cost of a home and its repairs into one mortgage. The limited version covers up to $75,000 of non-structural work. The standard version covers larger projects, requires at least $5,000 of work, and uses a HUD-approved consultant.',
 facts=[('Limited 203(k)','Up to $75,000 of non-structural work'),('Standard 203(k)','$5,000 minimum, larger or structural work'),('Works for','Buying or refinancing'),('Occupancy','Primary residence')],
 body=[('Limited or standard 203(k)?','''| | Limited 203(k) | Standard 203(k) |
| Renovation cost | Up to $75,000 | At least $5,000, within the FHA county limit |
| Structural work | Not allowed | Allowed |
| 203(k) consultant | Optional | Required |
| Good for | Kitchens, floors, paint, appliances, roof | Additions, structural repair, major remodels |'''),
 ('How does the process work?','''1. Get pre-approved and set a total budget for the home plus the work.
2. Find the home and get a detailed written bid from a licensed contractor.
3. The appraiser values the home as if the work were finished.
4. You close, and renovation money goes into an escrow account.
5. The contractor is paid in stages as work is completed.'''),
 ('What makes 203(k) loans go wrong?','''Usually the bids. Vague scopes and contractors who are not used to being paid in stages cause most delays. Choose the contractor early, get every line in writing, and leave room for surprises behind the walls.''')],
 faq=[('Can I do the work myself?','Generally no. Lenders expect licensed contractors, with narrow exceptions.'),
 ('Can I live in the home during the work?','Often yes with a limited 203(k). For major work, some mortgage payments may be financed while the home cannot be lived in.'),
 ('Can I use a 203(k) on a home I already own?','Yes, as a refinance that includes the renovation cost.')],
 src='203k fha27', note=FHA_NOTE)

page('/loans/one-time-close-construction/', kind='loan', name='One-Time Close Construction', goal='next', los='sheri chris michela',
 title='One-Time Close Construction Loans: How They Work', h1='One-time close construction loans',
 desc='Finance the build and the permanent mortgage with a single closing. How draws, interest-only payments, builder approval and conversion work.',
 answer='A one-time close construction loan combines the cost of building a home and your permanent mortgage into one loan with one closing. You close before work begins, make interest-only payments on the money released during the build, and the loan converts to your permanent mortgage when the home is finished.',
 facts=[('Closings','One, before work begins'),('Loan types','FHA, VA or conventional, if you qualify'),('During the build','Interest-only payments on funds released'),('Home types','Site-built, modular and eligible manufactured homes')],
 body=[('How does a one-time close loan work?','''1. Get pre-approved and set a total budget for the land and the build.
2. Choose a builder, who applies for approval with Fairway.
3. We review the plans, specifications and budget before closing.
4. You close once, before work begins.
5. Your builder is paid in stages, called draws, as inspections confirm progress.
6. When the home is finished and has its Certificate of Occupancy, the loan converts to your permanent mortgage.'''),
 ('What do I pay during construction?','''Interest only, and only on the money that has been released so far. Payments start small and rise as more of the budget is drawn. Plan for this alongside your current rent or mortgage, because you may be paying both until you move in.'''),
 ('One-time close or a renovation loan?','''| | One-time close | [203(k) renovation](/loans/renovation-203k/) |
| Best for | Building a new home | Repairing or updating an existing home |
| Closings | One | One |
| Contractor paid | In draws, after inspections | In stages, as work is completed |'''),
 ('What can slow a build down?','''Late changes are a common cause. Change orders have to be submitted before the work starts, and they can affect your budget. Settle the plans early and keep some savings aside for surprises.''')],
 faq=[('Can I use land I already own?','Often, yes. The value of your land may count toward the funds you need to bring to closing.'),
 ('Can I use a VA loan to build a home?','It is one of the options for those who qualify. See [VA loans](/loans/va/) for eligibility, and ask us about current construction terms.'),
 ('Can I choose my own builder?','Yes, but the builder needs to be approved, with a license and insurance where required.'),
 ('How much do I need to put down?','It depends on the loan type, your qualifications and any land you own. Ask a loan officer for the numbers on your project.')],
 src='fwotc', note=PROGRAM_NOTE + ' ' + VA_NOTE.replace('the U.S. Department of Veterans Affairs', 'HUD, FHA, the U.S. Department of Veterans Affairs'))

page('/loans/dscr/', kind='loan', name='DSCR Loans', goal='invest', los='sheri chris michael',
 title='DSCR Loans for Rental Property Investors', h1='DSCR loans for investors',
 desc='Qualify for a rental property loan based mainly on the rent instead of your personal income. How the DSCR ratio works, with an example.',
 answer='A DSCR loan lets real estate investors qualify based mainly on whether a property\'s rent can cover its monthly payment, instead of on personal income. Tax returns, W-2s and pay stubs may not be required. DSCR stands for debt service coverage ratio. Fairway calls its version Home Investor Advantage.',
 facts=[('Best for','Rental and investment property'),('Qualifies on','Rental income compared with the payment'),('Minimum ratio','0.75 to 1.25, depending on the option'),('Loan category','Non-QM'),('LLC ownership','Allowed on some options')],
 body=[('How is the DSCR ratio calculated?','''Divide the monthly rent by the full monthly housing payment. A ratio of 1.00 means the rent just covers the payment.

| | Example A | Example B |
| Monthly rent | $3,000 | $3,000 |
| Monthly payment | $2,500 | $3,200 |
| Ratio | 1.20 | About 0.94 |

These are illustrations, not quotes. Fairway currently offers options with minimum ratios from 0.75 to 1.25, so a property below 1.00 is not automatically ruled out.'''),
 ('What do lenders still check?','''- Your credit
- Savings left after closing, often called reserves
- A lease or an estimate of market rent
- An appraisal that confirms the value and what the home could rent for

Down payment and credit requirements depend on the loan amount, the property and the transaction.'''),
 ('DSCR or a conventional investment loan?','''A conventional loan uses your personal income and may cost less if you qualify easily. A DSCR loan can help if you are self-employed, or if your tax returns do not show the income you need. We can compare both. See [investment property loans](/investment-property/).'''),
 ('What does Non-QM mean?',NONQM)],
 faq=[('Can I use a DSCR loan for a short-term rental?','Often, yes. Eligible short-term rentals, including homes listed on rental platforms, may qualify. Some options have added restrictions.'),
 ('Can I buy the property in an LLC?','Some options allow it. Tell us before you write the offer.'),
 ('Can I refinance a rental I already own?','Yes, DSCR loans can be used to refinance an existing rental.'),
 ('Can I use a DSCR loan for the home I live in?','No. These loans are for investment property. If you are self-employed and buying a home to live in, look at [bank statement loans](/loans/bank-statement/).')],
 src='fwdscr fwnonqm qm', note=PROGRAM_NOTE)

page('/loans/bank-statement/', kind='loan', name='Bank Statement Loans', goal='next', los='sheri chris leonard',
 title='Bank Statement Loans for Self-Employed Borrowers', h1='Bank statement loans',
 desc='How self-employed borrowers can use bank deposits to show income for a mortgage, who it fits, what lenders look for and how it differs from a standard loan.',
 answer='A bank statement loan uses deposits in your bank accounts to show income, instead of relying only on tax returns. It is made for business owners, freelancers and contractors whose write-offs lower their taxable income. Expect a larger down payment than you would need with a standard loan.',
 facts=[('Best for','Self-employed borrowers'),('Income shown by','Personal or business bank statements'),('Tax returns','Not required on some programs'),('Down payment','Usually larger than a standard loan'),('Loan category','Non-QM')],
 body=[('Who is a bank statement loan for?','''- Business owners with large write-offs
- Freelancers and contractors
- Self-employed investors buying or refinancing property

You will need a history of self-employment that shows the business has been running steadily.'''),
 ('How does it compare with a standard loan?','''| | Bank statement loan | Standard loan |
| Income shown by | Bank deposits | Tax returns, W-2s and pay stubs |
| Down payment | Usually larger | As low as 3% for some buyers |
| Often fits | Income that tax returns understate | Income that is easy to document |

If your tax returns already support the loan you need, a standard loan may cost less. We will check that first. See [self-employed borrowers](/loans/self-employed/).'''),
 ('What should I have ready?','''- Complete statements, with every page. The number of months, and whether personal or business accounts count, depends on the program.
- Proof that your business is active
- An explanation for any large or unusual deposits
- Statements for the money you will use for the down payment and reserves'''),
 ('Are there other ways to show income?','''Yes. Fairway also offers Non-QM loans that use 1099s, or that count savings and investments as income, known as asset depletion. Investors can look at [DSCR loans](/loans/dscr/), which qualify mainly on the rent.'''),
 ('What does Non-QM mean?',NONQM)],
 faq=[('Do I need to provide tax returns?','Some programs let eligible borrowers qualify without them.'),
 ('What credit score do I need?','It varies by program. Ask a loan officer to review your full picture.'),
 ('Do all of my deposits count as income?','Not always. Transfers between your own accounts and one-time deposits generally are not income, so keep records that explain them.')],
 src='fwbank fwnonqm qm', note=PROGRAM_NOTE)

page('/loans/reverse-mortgage/', kind='loan', name='Reverse Mortgage', goal='retire', los='cathy michela sheri',
 title='Reverse Mortgage (HECM): How It Works and 2027 Limit', h1='Reverse mortgages',
 desc='How a reverse mortgage works for homeowners 62 and older, what you still have to pay, when the loan comes due, and the 2027 HECM limit of $1,283,100.',
 answer='A reverse mortgage lets homeowners 62 and older turn part of their home equity into cash with no required monthly mortgage payment. You keep title to the home. You must live there, maintain it, and keep paying property taxes and homeowners insurance. The loan is repaid when you sell, move out or pass away.',
 facts=[('Minimum age','62'),('Monthly mortgage payment','Not required'),('You still pay','Property taxes, insurance, HOA dues and upkeep'),('2027 HECM limit','$1,283,100'),('Counseling','Required, with a HUD-approved agency')],
 body=[('How does a reverse mortgage work?','''Most reverse mortgages are Home Equity Conversion Mortgages (HECMs), which are insured by FHA. Instead of you paying the lender each month, interest is added to the balance, so the amount you owe grows over time and your equity shrinks.

How much you can receive depends on the age of the youngest borrower, current rates and the home's value, counted up to $1,283,100 in 2027. Any existing mortgage is paid off first.'''),
 ('How can I receive the money?','''- A lump sum
- Monthly payments, for a set term or as long as you live in the home
- A line of credit to draw on when you need it
- A combination'''),
 ('When does the loan have to be repaid?','''- You sell the home
- The home is no longer your principal residence, including a stay in care of more than 12 months in a row
- The last borrower, or eligible non-borrowing spouse, passes away
- You stop paying property taxes or insurance, or let the home fall into disrepair

HECMs are non-recourse. You and your heirs will not owe more than the home is worth when the loan is repaid by selling it.'''),
 ('Is a reverse mortgage a good idea?','''It can be if you plan to stay in the home for years and can comfortably cover taxes, insurance and upkeep. It is often a poor fit if you expect to move soon, or if leaving the home debt-free to your heirs matters most.

Bring your family into the conversation. We would rather talk you out of the wrong loan than into it.''')],
 faq=[('Do I still own my home with a reverse mortgage?','Yes. You keep title. The lender has a lien, as with any mortgage.'),
 ('Can my heirs keep the home?','Yes, by repaying the loan, often through a refinance or savings. They can also sell the home and keep any equity that is left.'),
 ('Can I buy a home with a reverse mortgage?','Yes. A HECM for Purchase combines a large down payment with a reverse mortgage on the new home.'),
 ('Is the money taxable?','Loan proceeds are generally not treated as income, but they can affect needs-based benefits. Speak with a tax or benefits adviser.')],
 src='hecm hecmr fha27', note=HECM_NOTE)

# ------------------------------------------------------------------ who we help
page('/first-time-home-buyers/', kind='topic', name='First-time buyers', goal='first', los='aaron raquel haley sheri',
 title='First-Time Home Buyer Guide: Loans, Down Payment, Steps', h1='First-time home buyers',
 desc='A plain-English guide to buying your first home: how much down payment you need, which loans fit, the steps in order and the mistakes to avoid.',
 answer='Most first-time buyers do not need 20% down. Eligible buyers can put down as little as 3% on some conventional loans, 3.5% with FHA, and nothing with VA or USDA. Plan for closing costs too, which typically run 2% to 5% of the purchase price.',
 facts=[('Conventional','From 3% down for eligible buyers'),('FHA','From 3.5% down'),('VA and USDA','No down payment if you qualify'),('Closing costs','Typically 2% to 5% of the price')],
 body=[('Which loan is right for a first-time buyer?','''| Loan | Minimum down | Good to know |
| [Conventional](/loans/30-year-fixed/) | 3% | Mortgage insurance can be cancelled later |
| [FHA](/loans/fha/) | 3.5% | More flexible on credit |
| [VA](/loans/va/) | None for most | For eligible service members, veterans and some spouses |
| [USDA](/loans/usda/) | None | Eligible areas, with income limits |'''),
 ('What are the steps to buying a first home?','''1. **Talk to a loan officer first.** You will learn your real budget, and what to fix before it matters.
2. **Get pre-approved.** Sellers take you seriously, and you shop with confidence. Use our [document checklist](/guides/mortgage-pre-approval-checklist/).
3. **Find an agent and shop.** Look at the monthly payment, not only the price.
4. **Make an offer.** Your loan officer can speak with the listing agent about your financing.
5. **Inspect and appraise.** The inspection protects you. The appraisal protects the loan.
6. **Close.** You will get a Closing Disclosure at least three business days before you sign.'''),
 ('What mistakes should I avoid before closing?','''- Opening new credit cards or financing a car
- Changing jobs without telling your loan officer
- Moving large sums between accounts without a paper trail
- Spending your whole savings on the down payment'''),
 ('Is there down payment help?','''Many states, counties and cities offer assistance, usually with income and price limits. Programs open, close and run out of money, so ask us what is available where you are buying. [Aaron Hultin](/team/aaron-hultin/) is our Branch Affordable Lending Specialist.''')],
 faq=[('Who counts as a first-time buyer?','Under many programs, anyone who has not owned a principal residence in the past three years. You may qualify again even if you owned a home before.'),
 ('How long does it take to buy a home?','Once an offer is accepted, many purchases close in about 30 to 45 days. Finding the home is usually the longer part.'),
 ('Should I wait until I have 20% down?','Not automatically. Waiting avoids mortgage insurance, but prices and rates can move while you save. We can compare buying now with waiting.')],
 src='closing fnma fhadown cd vafee usda')

page('/refinance/', kind='topic', name='Refinancing', goal='refi', los='sheri chris leonard michael',
 title='Refinance Your Mortgage: Options, Costs and Break-Even', h1='Refinancing your mortgage',
 desc='Compare rate-and-term, cash-out, VA IRRRL and other refinance options, learn how to work out your break-even point, and see when to stay put.',
 answer='Refinancing replaces your current mortgage with a new one, usually to lower the rate, change the term, remove mortgage insurance or take cash out. It is worth doing when the savings outweigh the costs before you expect to sell or refinance again.',
 facts=[('Break-even','Closing costs ÷ monthly savings = months to recover'),('Cash-out','Usually keeps at least 20% equity on conventional loans'),('Right to cancel','Three business days on most primary-home refinances')],
 body=[('What types of refinance are there?','''| Type | What it does | Often used to |
| Rate-and-term | Changes the rate, the term or both | Lower the payment or pay off sooner |
| Cash-out | Replaces your loan with a larger one | Renovate, pay off debt, buy another property |
| [VA IRRRL](/loans/va/) | Streamlines an existing VA loan | Lower the rate with less paperwork |
| FHA to conventional | Changes the loan type | Remove FHA mortgage insurance |
| [Reverse mortgage](/loans/reverse-mortgage/) | Converts equity, age 62 and older | Remove a required monthly payment |'''),
 ('How do I work out my break-even point?','''Divide the total closing costs by the amount you save each month.

For example, if a refinance costs $4,800 and saves $200 a month, you break even in 24 months. If you plan to stay longer than that, it may be worthwhile. Also compare the total interest, because restarting a 30-year term can cost more overall even with a lower payment. Our [refinance timing guide](/guides/when-to-refinance/) goes further.'''),
 ('When should I not refinance?','''- You expect to move before you break even
- You would restart a long term for a small saving
- You would be using home equity for something that will not last
- Your current rate is already lower than what is available

We will tell you when staying put is the better plan. Every client gets an annual review for that reason.''')],
 faq=[('Does refinancing hurt my credit?','Expect a small, temporary dip from the credit inquiry and the new account. Mortgage inquiries made within a short shopping window are generally counted as one.'),
 ('Can I refinance with no closing costs?','You can avoid paying them upfront by taking a higher rate or adding them to the loan. Either way, you still pay them.'),
 ('Can I refinance an investment property?','Yes, although equity requirements and pricing are usually stricter than for a home you live in.')],
 src='resc toolkit irrrl fnma')

page('/investment-property/', kind='topic', name='Investment property', goal='invest', los='sheri chris michael leonard',
 title='Investment Property Loans: Down Payment and Reserves', h1='Investment property loans',
 desc='What it takes to finance a rental: 15% to 25% down, six months of reserves, how lenders count rental income, and other ways to structure the loan.',
 answer='For a conventional loan on an investment property, plan on at least 15% down for a single-family home and 25% for two to four units, plus about six months of payments in reserve. Lenders typically count 75% of the expected rent toward qualifying.',
 facts=[('One unit','15% down minimum, conventional'),('Two to four units','25% down minimum, conventional'),('Reserves','Six months of payments, more with several properties'),('Rental income','Usually counted at 75%')],
 body=[('How do lenders count rental income?','''Lenders usually start with the market rent or the lease, multiply it by 75% to allow for vacancy and repairs, and subtract the full housing payment. What is left can help or hurt your qualifying numbers.

How much of a positive figure you can use may depend on your experience managing rentals.'''),
 ('Do I have to buy as an investor?','''Not always. If you will live in the property, better terms may be available.

- **Two to four units, live in one:** [FHA](/loans/fha/) and [VA](/loans/va/) loans can both work.
- **Move out later:** many owners turn a former home into a rental after meeting the occupancy requirement.

Occupancy has to be truthful. Saying you will live in a home when you will not is mortgage fraud.'''),
 ('Can I use equity from my current home?','''Often, yes. A cash-out [refinance](/refinance/) or a second loan can provide the down payment. It also puts your home behind the investment, so run the numbers with a vacant unit in mind.'''),
 ('Second home or investment property?','''A second home is one you use yourself for part of the year. An investment property is mainly for rent. They have different down payment and pricing rules, so tell us how you plan to use it from the start.''')],
 faq=[('How many financed properties can I have?','Conventional rules generally allow up to ten for an investment property, with reserve requirements that increase as you add more.'),
 ('Can I buy a rental in another state?','Yes. We are licensed in many states, and we match you with a loan officer licensed where the property is.'),
 ('Can I qualify on the rent instead of my own income?','Possibly. A [DSCR loan](/loans/dscr/) looks mainly at whether the rent can cover the payment.'),
 ('Can I use projected short-term rental income?','Sometimes. The rules vary by loan type and need documentation, so raise it early.')],
 src='fnma fnmares fnmarent')

page('/military/', kind='topic', name='Military and first responders', goal='va', los='michela bonita sheri chris',
 title='Mortgages for Military Families, PCS Moves and First Responders', h1='Home loans for people who serve',
 desc='VA loans, PCS moves, buying from a distance and keeping your last home as a rental. Mortgage help for service members, veterans and first responders.',
 answer='Service members can often buy at a new duty station with no down payment through a VA loan, use orders to document income, and have a spouse meet the occupancy requirement. Our team includes a Navy veteran and an Army Airborne Reservist, and we are licensed in many of the states where families are stationed.',
 facts=[('VA down payment','None for most borrowers with full entitlement'),('Occupancy','Usually within 60 days, and a spouse can qualify'),('Reusable','Yes, the VA benefit is not one-time'),('Near Carlsbad','Marine Corps Base Camp Pendleton')],
 body=[('Can I buy a home during a PCS move?','''Yes. The usual order is:

1. Request your Certificate of Eligibility, or ask us to help.
2. Get pre-approved using your LES and your orders.
3. Shop in person on house-hunting leave, or by video with a local agent.
4. Close in person, by mail or, where allowed, with a power of attorney.

VA generally expects you to move in within a reasonable time, normally 60 days. If you are deployed or delayed, talk to us before you write the offer.'''),
 ('What happens to my current home when I get orders?','''| Option | Good to know |
| Sell | Can restore your VA entitlement for the next home |
| Rent it out | You may have remaining entitlement to buy again with VA |
| Refinance first | An IRRRL may lower the payment before you rent it |

The right choice depends on the rental market, your equity, and whether you plan to come back.'''),
 ('Do first responders get special programs?','''Our team offers American Frontline Rewards, a program built to give back to service members, veterans and first responders on their home loan. Ask your loan officer for current details and eligibility. Some local assistance programs also set aside funds for public safety workers.'''),
 ('Why work with this team?','''- [Bonita Bischoff](/team/bonita-bischoff/) served in the U.S. Navy as an air traffic controller.
- [Michela Griffin](/team/michela-griffin/) specializes in VA and relocation loans.
- [Sheri Arnold](/team/sheri-arnold/) serves on the board of the Navy League of San Diego.

Learn how [VA loans](/loans/va/) and the [VA funding fee](/guides/va-funding-fee/) work.''')],
 faq=[('Can I count BAH as income?','Yes. Basic Allowance for Housing can generally be used to qualify.'),
 ('Do I need to be stationed in California to work with you?','No. We match you with a loan officer licensed in the state where you are buying.'),
 ('Can I use a VA loan for a second duty station home?','Often, if you have enough remaining entitlement and will live in the new home.')],
 src='vaelig vaocc valimit vafee', note=VA_NOTE)

# ------------------------------------------------------------------ guides
page('/guides/mortgage-pre-approval-checklist/', kind='guide', name='Pre-approval checklist', goal='first', los='sheri aaron raquel',
 title='Mortgage Pre-Approval Checklist: Documents You Need', h1='Mortgage pre-approval checklist',
 desc='Every document you need for a mortgage pre-approval, including what self-employed and VA borrowers should add, and how pre-approval differs from pre-qualification.',
 answer='For a mortgage pre-approval, have your photo ID, recent pay stubs, two years of W-2s, two months of bank statements and permission for a credit check. Self-employed borrowers should add two years of tax returns. VA borrowers should add a Certificate of Eligibility or DD-214.',
 facts=[],
 body=[('What documents do I need?','''| Situation | Have ready |
| Everyone | Photo ID, Social Security number, two years of addresses |
| Employees | Pay stubs from the last 30 days, two years of W-2s |
| Self-employed | Two years of personal and business tax returns, year-to-date profit and loss |
| Down payment and reserves | Two months of statements, all pages, for each account |
| Gift funds | Signed gift letter and proof of the transfer |
| VA borrowers | Certificate of Eligibility, DD-214 or statement of service |
| Current homeowners | Mortgage statement, tax bill, insurance page, any leases |'''),
 ('Pre-qualification or pre-approval?','''A pre-qualification is a quick estimate based on what you tell a lender. A pre-approval is based on documents and a credit check, so sellers give it more weight. Neither is a final commitment to lend.'''),
 ('How do I keep my approval on track?','''- Send complete documents, with every page
- Keep paying every bill on time
- Do not open or close credit accounts
- Explain any large deposit before you are asked
- Tell your loan officer about any job change right away''')],
 faq=[('How long does a pre-approval last?','Often 60 to 90 days, because credit reports and documents expire. It can be refreshed.'),
 ('Does a pre-approval hurt my credit?','It involves a credit inquiry, which usually has a small and temporary effect.'),
 ('How far ahead should I get pre-approved?','Before you tour homes seriously. If your credit or savings need work, start several months early.')],
 src='toolkit')

page('/guides/closing-costs/', kind='guide', name='Closing costs', goal='next', los='sheri chris haley',
 title='How Much Are Closing Costs? What Buyers Pay and Why', h1='How much are closing costs?',
 desc='Closing costs typically run 2% to 5% of the purchase price. See what is included, which costs you can shop for, and how to lower cash due at closing.',
 answer='Closing costs typically range from 2% to 5% of the purchase price, not including your down payment, according to the Consumer Financial Protection Bureau. On a $600,000 home, that is $12,000 to $30,000. The amount depends on your state, loan type, and prepaid taxes and insurance.',
 facts=[],
 body=[('What is included in closing costs?','''| Category | Examples | Can you shop for it? |
| Lender charges | Origination, underwriting, discount points | Yes, by comparing lenders |
| Third-party services | Title, escrow or settlement, survey | Often |
| Fixed services | Appraisal, credit report, flood check | No, the lender chooses |
| Government charges | Recording fees, transfer taxes | No |
| Prepaids and escrow | Insurance, property taxes, daily interest | Partly, such as insurance |'''),
 ('How do I find out my exact costs?','''You will receive a Loan Estimate within three business days of applying. Use it to compare lenders line by line. Then you will receive a Closing Disclosure at least three business days before closing. Put the two side by side and ask about anything that changed.'''),
 ('How can I lower what I pay at closing?','''- Ask the seller for a credit, within your loan program's limits
- Take a lender credit in exchange for a higher rate
- Shop for title and homeowners insurance
- Close near the end of the month to reduce prepaid interest
- Check for local assistance programs''')],
 faq=[('Can closing costs be added to the loan?','On a purchase, usually only certain fees, such as the VA funding fee or FHA upfront premium. On a refinance, often yes, if you have enough equity.'),
 ('Who pays closing costs, the buyer or the seller?','Both usually pay some. Who pays what is negotiable, and local custom varies.'),
 ('Is the down payment part of closing costs?','No. It is separate, although both are due at closing.')],
 src='closing cd toolkit')

page('/guides/fixed-vs-adjustable-rate-mortgage/', kind='guide', name='Fixed vs. adjustable', goal='next', los='chris sheri leonard',
 title='Fixed vs. Adjustable-Rate Mortgage: How to Choose', h1='Fixed vs. adjustable-rate mortgage',
 desc='Compare fixed and adjustable-rate mortgages on payment, risk and flexibility, with three questions that usually settle the decision.',
 answer='Choose a fixed rate if you plan to stay long term or want a payment that will not surprise you. Consider an adjustable rate if you are confident you will sell or refinance before the fixed period ends, and could still afford the highest payment the loan allows.',
 facts=[],
 body=[('How do they compare?','''| | Fixed rate | Adjustable rate |
| Starting rate | Usually higher | Often lower |
| Payment stability | Principal and interest never change | Can change after the fixed period |
| If rates fall | Refinance to benefit | May adjust down on its own |
| If rates rise | You are protected | Payment can rise, up to the caps |
| Best time frame | Long or unknown | Short and well defined |'''),
 ('Which three questions usually decide it?','''1. **How long will you keep this loan?** Not the house, the loan.
2. **Could you afford the maximum payment?** Look at the lifetime cap, not the starting rate.
3. **How big is the difference today?** If the gap is small, the extra risk may buy you very little.'''),
 ('What should I ask a lender about an ARM?','''- How long is the rate fixed, and how often does it change after that?
- What are the initial, periodic and lifetime caps?
- What index and margin does it use?
- What is the highest payment possible, and when could it happen?''')],
 faq=[('Are adjustable-rate mortgages risky?','They carry more payment risk than fixed loans. Caps limit the increase, and today\'s lenders must check that you can repay, but the payment can still rise a lot.'),
 ('Can I switch from an ARM to a fixed rate?','Usually by refinancing, which means qualifying again and paying closing costs.')],
 src='toolkit')

page('/guides/fha-vs-conventional-loan/', kind='guide', name='FHA vs. conventional', goal='first', los='aaron raquel sheri',
 title='FHA vs. Conventional Loan: Which Costs Less in 2027?', h1='FHA vs. conventional loan',
 desc='FHA and conventional loans compared on down payment, credit, mortgage insurance and 2027 limits, and how to tell which one costs you less.',
 answer='FHA is usually easier to qualify for with a credit score below the high 600s. Conventional often costs less over time with stronger credit, because private mortgage insurance can be cancelled and there is no upfront premium. The surest way to decide is to price both on the same day.',
 facts=[],
 body=[('How do FHA and conventional loans compare?','''| | FHA | Conventional |
| Minimum down payment | 3.5% with a 580+ score | 3% for eligible buyers |
| Upfront mortgage insurance | 1.75% of the loan | None |
| Monthly mortgage insurance | 11 years or life of loan | Can be cancelled at 80% of original value |
| 2027 one-unit limit | $556,010 to $1,283,100 by county | $855,400 to $1,283,100 by county |
| Property use | Primary home | Primary, second home or rental |'''),
 ('When is FHA the better choice?','''- Your score is in the lower or middle range
- You have had a recent credit setback
- Your debts are high compared with your income
- You are buying two to four units and will live in one'''),
 ('When is conventional the better choice?','''- Your credit is strong
- You can put down more, or expect to reach 20% equity soon
- You are buying a second home or a rental
- The property may not meet FHA condition standards'''),
 ('Can I switch from FHA to conventional later?','''Yes, by refinancing once your credit and equity support it. Many owners do this to drop FHA mortgage insurance. Our [refinance page](/refinance/) explains how to check whether it pays off.''')],
 faq=[('Do sellers prefer conventional offers?','Some do, because of FHA appraisal standards. A complete pre-approval and a quick call from your loan officer can help.'),
 ('Is mortgage insurance the same on both?','No. FHA charges an upfront and an annual premium at set rates. Conventional PMI depends on your credit and down payment.')],
 src='fhadown fhamip fha27 fhfa pmi fnma', note=FHA_NOTE)

page('/guides/va-funding-fee/', kind='guide', name='VA funding fee', goal='va', los='michela bonita sheri',
 title='VA Funding Fee: Rates, Exemptions and Refunds', h1='VA funding fee: rates and who is exempt',
 desc='Current VA funding fee rates for purchase, cash-out and IRRRL loans, the full list of exemptions, how to get a refund, and a worked example.',
 answer='The VA funding fee is a one-time charge of 2.15% of the loan on first use with less than 5% down, or 3.3% after first use. Putting 5% or more down lowers it. Veterans receiving VA disability compensation, some surviving spouses and active-duty Purple Heart recipients do not pay it.',
 facts=[],
 body=[('What are the current VA funding fee rates?','''| Loan | First use | After first use |
| Purchase, less than 5% down | 2.15% | 3.3% |
| Purchase, 5% to under 10% down | 1.5% | 1.5% |
| Purchase, 10% or more down | 1.25% | 1.25% |
| Cash-out refinance | 2.15% | 3.3% |
| IRRRL (streamline refinance) | 0.5% | 0.5% |

These rates have applied since April 7, 2023.'''),
 ('Who does not have to pay?','''According to VA, you are exempt if any of these is true:

- You receive VA compensation for a service-connected disability
- You are eligible for that compensation but receive retirement or active-duty pay instead
- You are a surviving spouse receiving Dependency and Indemnity Compensation
- You are a service member with a proposed or memorandum rating, before closing, showing you are eligible for compensation from a pre-discharge claim
- You are on active duty and provide evidence of a Purple Heart on or before closing'''),
 ('What does the fee look like on a real loan?','''On a $700,000 loan with nothing down, a first-time user would owe $15,050 (2.15%). A repeat user would owe $23,100 (3.3%). With 5% down on a $700,000 home, the loan is $665,000 and the fee drops to $9,975 (1.5%).

You can pay it at closing or add it to the loan. Financing it means you also pay interest on it.'''),
 ('Can I get a refund?','''Possibly. If VA later awards you disability compensation with an effective date before your loan closed, you may be due a refund. Contact your VA regional loan center. A rating proposed after closing does not count.''')],
 faq=[('Is the VA funding fee the same as mortgage insurance?','No. It is a one-time charge that helps keep the program running. VA loans have no monthly mortgage insurance.'),
 ('Can the seller pay my VA funding fee?','Yes, if you negotiate it, within VA\'s limits on seller concessions.')],
 src='vafee', note=VA_NOTE)

page('/guides/conforming-loan-limits-2027/', kind='guide', name='2027 loan limits', goal='next', los='sheri michael christy',
 title='2027 Conforming Loan Limits: San Diego, Las Vegas, Seattle Area', h1='2027 conforming loan limits',
 desc='The 2027 conforming loan limit is $855,400, and $1,143,100 in San Diego County. Official one- to four-unit limits for San Diego, Clark, Snohomish and Loudon.',
 answer='The 2027 baseline conforming loan limit is $855,400 for a one-unit home, up $22,650 from 2026. In high-cost areas it goes up to $1,283,100. San Diego County is $1,143,100, Snohomish County is $1,063,750, and Clark County, Nevada and Loudon County, Tennessee use the baseline.',
 facts=[],
 body=[('What are the 2027 limits near our offices?','''| County | One unit | Two units | Three units | Four units |
| [San Diego, CA](/locations/carlsbad-ca/) | $1,143,100 | $1,463,400 | $1,768,900 | $2,198,300 |
| [Clark, NV](/locations/las-vegas-nv/) | $855,400 | $1,095,250 | $1,323,900 | $1,645,350 |
| [Snohomish, WA](/locations/mountlake-terrace-wa/) | $1,063,750 | $1,361,800 | $1,646,100 | $2,045,700 |
| [Loudon, TN](/locations/loudon-tn/) | $855,400 | $1,095,250 | $1,323,900 | $1,645,350 |

Source: FHFA county loan limit list for 2027.'''),
 ('What changed from 2026?','''The baseline rose from $832,750 to $855,400, or about 2.7%, following the change in average U.S. home prices. San Diego County rose from $1,104,000 to $1,143,100.'''),
 ('What if I need to borrow more than the limit?','''A loan above the limit is a [jumbo loan](/loans/jumbo/). You can also put more down to stay under it, or use a [VA loan](/loans/va/), which has no limit if you have full entitlement.'''),
 ('Do FHA loans use the same limits?','''No. FHA sets its own by county. For 2027, the one-unit floor is $556,010 and the ceiling is $1,283,100. See [FHA loans](/loans/fha/).''')],
 faq=[('When do the 2027 limits take effect?','January 1, 2027.'),
 ('Does the limit apply to the price or the loan?','The loan. You can buy a more expensive home with a conforming loan if your down payment covers the difference.')],
 src='fhfa fha27 valimit')

page('/guides/when-to-refinance/', kind='guide', name='When to refinance', goal='refi', los='sheri chris michael',
 title='When Should You Refinance? The Break-Even Test', h1='When should you refinance?',
 desc='Use the break-even test to decide whether to refinance, see why the "1% rule" can mislead you, and learn five good reasons beyond a lower rate.',
 answer='Refinance when you will keep the new loan long enough to recover its costs. Divide the closing costs by your monthly savings to get the break-even point in months. If you expect to sell or refinance again before then, it usually is not worth it.',
 facts=[],
 body=[('How does the break-even test work?','''| | Example A | Example B |
| Closing costs | $6,000 | $6,000 |
| Monthly savings | $250 | $90 |
| Break-even | 24 months | About 67 months |
| Staying five years? | Likely worth it | Probably not |

These are illustrations, not quotes. Your costs and savings will differ.'''),
 ('Is the "1% rule" true?','''Not reliably. The old advice says to wait until rates are 1% lower than yours. On a large loan, a smaller drop can pay for itself quickly. On a small loan, a full 1% might not. Use the break-even math instead of a rule of thumb.'''),
 ('What are good reasons besides a lower rate?','''- Moving from an adjustable to a fixed rate before it adjusts
- Removing FHA mortgage insurance
- Shortening the term
- Removing a former spouse or co-borrower from the loan
- Funding a renovation that adds lasting value'''),
 ('What do people forget to check?','''The remaining term. If you are eight years into a 30-year loan and start a new 30-year loan, you could lower the payment and still pay more interest in total. Ask for a term that matches the years you have left, or keep paying the old amount.''')],
 faq=[('How soon can I refinance after buying?','It depends on the loan. Many conventional rate-and-term refinances have no long wait. Cash-out, FHA and VA refinances usually have waiting periods.'),
 ('How often should I check?','Once a year, or when rates move sharply. Our team reviews every client\'s loan each year.')],
 src='resc toolkit')
