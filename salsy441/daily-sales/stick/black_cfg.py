# word index of each scene start comes from the white render's SCENES (same voice/words.json)
CTA = lambda i: (i, "SEE YOU TOMORROW", ["FOLLOW FOR", "MORE SALES", "RULES"], "", [("star", "", 0.3, "C")])
CFG = {}
CFG["25-1"] = dict(figs="two", names=("YOU", "BUYER"), scenes=[
 (0, "SALES PITCH", ["YOUR PITCH", "IS TOO LONG"], "THEY STOPPED LISTENING", [("bub", "AND ALSO OUR...", 0, "L"), ("clk", "2 MIN", 0, "C"), ("bub", "ZZZ", 0, "R")]),
 (5, "PITCH IT FAST", ["ONE", "SENTENCE"], "", [("clk", "10 SECONDS", 0.2, "C")]),
 (13, "THE FORMULA", ["WHO +", "PROBLEM +", "RESULT"], "", [("tag", "WHO", 0.2, "L"), ("tag", "PROBLEM", 1.4, "C"), ("tag", "RESULT", 2.8, "R")]),
 (27, "THAT'S ALL", ["THAT'S", "ALL."], "", [("ok", "", 0.2, "C")]),
 (29, "LONG PITCH", ["ALL ABOUT", "YOU"], "", [("bub", "WE, OUR, US", 0.3, "L"), ("x", "", 1.5, "R")]),
 (38, "SHORT PITCH", ["ALL ABOUT", "THEM"], "", [("bub", "YOUR PROBLEM", 0.3, "L"), ("ok", "", 1.5, "R")]),
 (48, "THE RULE", ["10 SECONDS.", "ONE LINE.", "STOP."], "", [("clk", "10 SEC", 0.2, "C")]),
 (54, "BUYERS BUY", ["CLARITY"], "NOT INFORMATION", [("tag", "CLEAR", 0.3, "L"), ("x", "TOO MUCH", 1.2, "R")]),
 (59, "YOUR FIRST LINE", ["DECIDES:", "STAY OR", "HANG UP"], "", [("ok", "STAY", 0.5, "L"), ("x", "HANG UP", 1.4, "R")]),
 (69, "PRACTICE", ["SAY IT OUT", "LOUD ONCE"], "BEFORE YOUR NEXT CALL", [("bub", "WHO. PROBLEM. RESULT.", 0.3, "L")]),
 (78, "THEN", ["LET THEM", "ANSWER"], "ASK FOR THE NEXT STEP", [("q", "", 0.3, "R"), ("tag", "NEXT STEP?", 1.6, "L")]),
 CTA(87)])
CFG["25-2"] = dict(figs="two", names=("YOU", "CUSTOMER"), scenes=[
 (0, "NEW BUSINESS OWNER?", ["STOP SAYING", "YES TO EVERY", "CUSTOMER"], "", [("bub", "YES. YES. YES.", 0, "L"), ("x", "", 0, "C")]),
 (7, "TIPS FOR NEW OWNERS", ["SAY NO", "MORE OFTEN"], "", [("x", "", 0.3, "C")]),
 (13, "WRONG CUSTOMERS", ["EAT THE TIME", "OF THE RIGHT", "ONES"], "", [("clk", "TIME LEFT", 0.3, "C")]),
 (22, "THE FIX", ["KNOW WHO", "YOU SERVE"], "SAY NO TO THE REST", [("tag", "SAY NO", 0.5, "L"), ("tag", "RAISE PRICE", 2.5, "R")]),
 (37, "THE MATH", ["1 GOOD =", "10 BAD"], "", [("coin", "GOOD", 0.3, "L"), ("coin", "10 BAD", 1.4, "R")]),
 (45, "PRICE ARGUER", ["WILL ARGUE", "ABOUT", "EVERYTHING"], "", [("bub", "WHY SO MUCH?", 0.3, "R")]),
 (55, "NO RESPECT", ["FOR YOUR TIME", "= NO RESPECT", "FOR YOUR OFFER"], "", [("clk", "LATE AGAIN", 0.4, "C")]),
 (66, "FIRE THEM", ["FAST."], "", [("x", "", 0.2, "C")]),
 (69, "YOUR CALENDAR", ["IS YOUR", "PRODUCT"], "PROTECT IT", [("cal", "MON|TUE", 0.3, "T")]),
 (76, "BEST BUSINESS", ["REPEAT", "BUYERS"], "NOT ONE-TIME JOBS", [("ok", "REPEAT", 0.4, "L"), ("x", "ONE-TIME", 1.6, "R")]),
 CTA(87)])
CFG["25-3"] = dict(figs="one", names=("YOU",), scenes=[
 (0, "SAVE 1 DOLLAR TODAY", ["TWO", "TOMORROW"], "", [("coin", "$1", 0, "L"), ("coin", "$2", 0, "R")]),
 (6, "SMALL SAVINGS", ["START", "STUPIDLY", "SMALL"], "", [("coin", "$1", 0.3, "C")]),
 (15, "30 DAYS", ["$465"], "ONE MORE DOLLAR EACH DAY", [("bar", "30 DAYS", 0.3, "T")]),
 (28, "THE RICH", ["STARTED WITH", "SPARE CHANGE"], "NOT A WINDFALL", [("coin", "CHANGE", 0.4, "L"), ("x", "WINDFALL", 1.5, "R")]),
 (40, "AUTOMATIC", ["BORING", "WORKS"], "", [("tag", "AUTO TRANSFER", 0.4, "C")]),
 (48, "MISSED A DAY?", ["START AGAIN", "AT $1"], "", [("x", "MISSED", 0.2, "L"), ("coin", "$1", 1.6, "R")]),
 (60, "SAVING IS", ["NEVER", "STOPPING"], "NOT HOW MUCH YOU MAKE", [("bar", "KEEP GOING", 0.3, "T")]),
 (73, "TODAY", ["OPEN A", "SEPARATE", "ACCOUNT"], "OUT OF SIGHT", [("tag", "SAVINGS", 0.4, "C")]),
 CTA(85)])
CFG["26-1"] = dict(figs="two", names=("YOU", "BUYER"), scenes=[
 (0, "THE SALE DIES WHEN", ["TOO MANY", "CHOICES"], "", [("tag", "1  2  3  4", 0, "T"), ("tag", "5  6  7  8", 0, "C"), ("x", "", 0, "R")]),
 (6, "TWO, NOT EIGHT", ["GIVE TWO", "OPTIONS"], "", [("tag", "A", 0.3, "L"), ("tag", "B", 0.6, "R")]),
 (18, "8 CHOICES", ["THEY FREEZE", "AND LEAVE"], "", [("q", "", 0.3, "R"), ("x", "", 1.5, "L")]),
 (28, "TWO GOOD OPTIONS", ["RECOMMEND", "ONE"], "AND SAY WHY", [("tag", "A", 0.3, "L"), ("tag", "B  BEST FOR YOU", 0.8, "R")]),
 (38, "A CLEAR PICK", ["FEELS LIKE", "HELP"], "NOT PRESSURE", [("ok", "HELP", 0.4, "C")]),
 (46, "ASK FIRST", ["WHAT MATTERS", "MOST?"], "THEN MATCH ONE OPTION", [("q", "", 0.3, "R"), ("tag", "MATCH", 2.0, "C")]),
 (58, "DIFFERENT PRICE?", ["ONE STEP UP", "OR ONE", "STEP DOWN"], "", [("tag", "UP", 0.4, "L"), ("tag", "DOWN", 1.6, "R")]),
 (72, "NEVER", ["HAND OVER", "A MENU"], "AND HOPE", [("x", "", 0.3, "C")]),
 (81, "EASY DECISION", ["EARNS", "TRUST"], "", [("ok", "TRUST", 0.4, "C")]),
 CTA(90)])
CFG["26-2"] = dict(figs="two", names=("YOU", "BUYER"), scenes=[
 (0, "NEGOTIATION TRICK", ["REPEAT THEIR", "LAST THREE", "WORDS"], "", [("bub", "I NEED A LOWER PRICE", 0, "R"), ("bub", "A LOWER PRICE?", 0, "L")]),
 (5, "THE SIMPLEST SKILL", ["PERSUASION", "TODAY"], "", [("star", "", 0.3, "C")]),
 (20, "BUYER SAYS", ["I NEED A", "LOWER PRICE"], "", [("bub", "I NEED A LOWER PRICE", 0.2, "R"), ("bub", "A LOWER PRICE?", 2.4, "L")]),
 (34, "THEY KEEP TALKING", ["THE REAL", "REASON", "COMES OUT"], "", [("bub", "...BUDGET IS FROZEN", 0.8, "R")]),
 (43, "MOST SELLERS", ["DEFEND", "THE PRICE"], "AND LOSE THE DEAL", [("x", "", 0.4, "C")]),
 (54, "MIRRORING", ["KEEPS THEM", "TALKING"], "", [("bub", "TELL ME MORE", 0.4, "R")]),
 (66, "LISTEN FOR", ["THE FEELING", "BEHIND THE", "WORDS"], "", [("q", "", 0.5, "R")]),
 (77, "THEN ASK", ["ONE CLEAR", "QUESTION"], "ABOUT THAT REASON", [("tag", "ONE QUESTION", 0.4, "L")]),
 (85, "KEEP CALM", ["LET SILENCE", "DO THE WORK"], "", [("clk", "3 SEC", 0.4, "C")]),
 CTA(96)])
CFG["26-3"] = dict(figs="one", names=("YOU",), scenes=[
 (0, "YOUR BUDGET", ["ONLY NEEDS", "THREE", "NUMBERS"], "", [("num", "20 CATEGORIES", 0, "C"), ("x", "", 0, "T")]),
 (6, "BEGINNER SETUP", ["NEEDS", "SAVINGS", "FUN"], "", [("tag", "NEEDS", 0.4, "L"), ("tag", "SAVINGS", 1.4, "C"), ("tag", "FUN", 2.4, "R")]),
 (18, "FIRST", ["PAY THE", "MUSTS"], "THEN PAY YOURSELF", [("tag", "NEEDS", 0.3, "L"), ("tag", "SAVINGS", 2.4, "R")]),
 (31, "THEN", ["GUILT-FREE", "FUN MONEY"], "", [("tag", "FUN", 0.4, "C")]),
 (37, "BUDGETS FAIL", ["20 TINY", "CATEGORIES"], "", [("x", "", 0.4, "C")]),
 (46, "THREE NUMBERS", ["ARE EASY", "EVERY FRIDAY"], "", [("cal", "FRI|FRI", 0.4, "T")]),
 (59, "SAVINGS", ["AUTOMATIC", "ON PAYDAY"], "BEFORE YOU SEE IT", [("coin", "AUTO", 0.4, "C")]),
 (69, "FUN MONEY", ["KEEPS YOU", "FROM QUITTING"], "", [("ok", "STAYS", 0.4, "C")]),
 (82, "CHECK IT", ["ONCE A WEEK"], "NOT EVERY DAY", [("cal", "1X|WEEK", 0.4, "T")]),
 CTA(92)])
CFG["27-1"] = dict(figs="two", names=("YOU", "BOSS"), scenes=[
 (0, "ASK FOR A RAISE", ["BRING A", "RECEIPT"], "NOT FEELINGS", [("x", "I WORKED HARD", 0, "L"), ("ok", "THE RECEIPT", 0, "R")]),
 (6, "HOW TO ASK", ["BRING", "NUMBERS"], "NOT FEELINGS", [("num", "42K", 0.4, "C")]),
 (19, "WHAT CHANGED", ["ROLE,", "REVENUE,", "SAVINGS"], "AND NEW WORK", [("tag", "REVENUE 42K", 0.4, "L"), ("tag", "SAVED 6K", 1.8, "C"), ("tag", "3 ROLES", 3.2, "R")]),
 (41, "KNOW THE MARKET", ["ONE EXACT", "FIGURE"], "NOT A RANGE", [("num", "$X", 0.4, "C")]),
 (58, "ASK FOR IT", ["NUMBER +", "DATE"], "THEN STAY QUIET", [("cal", "$X|DATE", 0.4, "T"), ("clk", "SILENCE", 1.6, "R2")]),
 (71, "BUDGET TIGHT?", ["ASK WHAT", "RESULT WINS", "IT"], "AND SET A REVIEW DATE", [("q", "", 0.4, "R"), ("cal", "REVIEW|DATE", 2.4, "L2")]),
 (90, "NEVER SAY", ["I WORKED", "HARD"], "PROVE THE VALUE", [("x", "", 0.4, "L"), ("ok", "VALUE", 1.8, "R")]),
 CTA(106)])
CFG["27-2"] = dict(figs="one", names=("YOU",), scenes=[
 (0, "FINANCIAL GOALS", ["125 DOLLARS", "A WEEK =", "5,000"], "", [("coin", "$125", 0, "L"), ("num", "$5,000", 0, "R")]),
 (6, "TURN A DREAM", ["INTO A", "WEEKLY", "NUMBER"], "", [("tag", "DREAM", 0.3, "L"), ("tag", "$ / WEEK", 1.8, "R")]),
 (20, "WRITE DOWN", ["THE AMOUNT", "AND THE DATE"], "", [("tag", "$5,000", 0.5, "L"), ("tag", "IN 10 MONTHS", 1.6, "R")]),
 (34, "THE MATH", ["10 MONTHS", "= $125 A WEEK"], "", [("bar", "5,000 IN 10 MONTHS", 0.3, "T"), ("coin", "$125 / WEEK", 1.4, "C")]),
 (45, "AUTOMATIC", ["MOVE IT ON", "PAYDAY"], "BEFORE YOU SEE IT", [("tag", "AUTO TRANSFER", 0.4, "C")]),
 (56, "KEEP IT VISIBLE", ["CHECK ONCE", "A WEEK"], "", [("cal", "1X|WEEK", 0.4, "T")]),
 (70, "NUMBER TOO HIGH?", ["EXTEND", "THE DATE"], "DO NOT QUIT THE HABIT", [("cal", "11|12", 0.5, "T"), ("x", "QUIT", 2.0, "R2")]),
 (84, "BIG GOALS", ["ONE NUMBER", "YOU CAN", "REPEAT"], "", [("num", "$125", 0.4, "C")]),
 CTA(98)])
CFG["27-3"] = dict(figs="two", names=("YOU", "BUYER"), scenes=[
 (0, "HIGH TICKET CLOSING", ["BIG DEALS", "DIE ON RISK"], "NOT PRICE", [("num", "$10,000", 0, "L"), ("x", "RISK", 0, "R")]),
 (7, "THE REAL PROBLEM", ["A SAFE", "FIRST YES"], "NOT A LOUDER PITCH", [("ok", "SAFE", 0.4, "C")]),
 (25, "THE BUYER FEARS", ["THE WRONG", "CHOICE"], "NOT THE NUMBER", [("q", "", 0.4, "R"), ("num", "$10,000", 0.4, "L")]),
 (45, "OFFER A SMALL", ["FIRST STEP"], "ONE AUDIT. ONE SESSION. ONE PILOT.", [("tag", "AUDIT", 0.4, "L"), ("tag", "SESSION", 1.4, "C"), ("tag", "PILOT", 2.4, "R")]),
 (58, "SHOW HOW", ["IT ENDS"], "WHAT THEY GET BACK", [("tag", "CLEAR EXIT", 0.4, "C")]),
 (69, "SMALL RISK", ["EASY", "DECISION"], "", [("ok", "", 0.4, "C")]),
 (78, "THEN EARN", ["THE BIGGER", "YES"], "WITH RESULTS", [("star", "", 0.4, "C")]),
 CTA(89)])
CFG["28-1"] = dict(figs="two", names=("YOU", "BUYER"), scenes=[
 (0, "CLOSING TECHNIQUE", ["STOP ASKING", "IF THEY ARE", "READY"], "", [("bub", "READY?", 0, "L"), ("bub", "NO. NOT TODAY.", 0, "R"), ("x", "", 0, "C")]),
 (6, "BETTER CLOSE", ["OFFER A", "START DATE"], "", [("cal", "MONDAY|THURSDAY", 0.4, "T")]),
 (23, "ARE YOU READY?", ["HANDS THEM", "THE EASY NO"], "", [("bub", "READY?", 0.3, "L"), ("bub", "NO.", 1.6, "R")]),
 (38, "INSTEAD, ASK", ["MONDAY OR", "THURSDAY?"], "BOTH MOVE THE DEAL FORWARD", [("cal", "MONDAY|THURSDAY", 0.5, "T"), ("ok", "", 2.0, "C")]),
 (53, "THEY NAME A DATE", ["THE DECISION", "IS MADE"], "ONLY THE CALENDAR IS LEFT", [("cal", "THU|THU", 0.4, "T")]),
 (69, "THEY STALL?", ["ASK WHAT", "MAKES IT", "SAFER"], "FIX IT. OFFER TWO DATES AGAIN", [("q", "", 0.4, "R"), ("cal", "MON|THU", 2.6, "L2")]),
 (88, "POLITE MAYBE", ["IS STILL", "A NO"], "KEEP MOVING", [("x", "MAYBE", 0.4, "C")]),
 CTA(103)])
CFG["28-2"] = dict(figs="two", names=("YOU", "SHOPPER"), scenes=[
 (0, "SHOP TIP", ["YOUR BEST", "SALESPERSON", "IS A QUESTION"], "", [("q", "", 0, "C"), ("bub", "JUST LOOKING", 0, "R")]),
 (6, "BEFORE THE PRODUCT", ["ASK", "FIRST"], "", [("q", "", 0.3, "C")]),
 (17, "ASK THIS", ["WHAT BROUGHT", "YOU IN TODAY?"], "THEN LET THEM FINISH", [("bub", "WHAT BROUGHT YOU IN?", 0.3, "L"), ("clk", "LISTEN", 1.8, "R2")]),
 (30, "THEIR ANSWER", ["TELLS YOU", "EVERYTHING"], "", [("tag", "PROBLEM", 0.4, "L"), ("tag", "BUDGET", 1.4, "C"), ("tag", "SPEED", 2.4, "R")]),
 (44, "SHOW ONLY", ["TWO THINGS"], "THAT SOLVE THEIR PROBLEM", [("tag", "A", 0.4, "L"), ("tag", "B", 0.8, "R"), ("x", "WHOLE STORE", 2.2, "C")]),
 (63, "JUST LOOKING?", ["LOOKING FOR", "WHAT EXACTLY?"], "A BROWSER BECOMES A BUYER", [("bub", "JUST LOOKING", 0.3, "R"), ("bub", "FOR WHAT EXACTLY?", 2.4, "L")]),
 (83, "NOT A LOUDER PITCH", ["THE RIGHT", "FIRST", "QUESTION"], "", [("q", "", 0.4, "C")]),
 CTA(97)])
CFG["28-3"] = dict(figs="one", names=("YOU",), scenes=[
 (0, "YOUR FIRST $1,000", ["IS ONE", "BILL"], "", [("tag", "$95 / MONTH", 0, "C"), ("q", "", 0, "T")]),
 (7, "BEGINNER SAVING", ["START WITH", "THE BORING", "BILL"], "", [("coin", "$95", 0.4, "C")]),
 (19, "ONE PAGE", ["LIST EVERY", "RECURRING", "CHARGE"], "CIRCLE THE FORGOTTEN ONE", [("tag", "STREAMING", 0.4, "L"), ("tag", "GYM", 1.2, "C"), ("tag", "FORGOTTEN", 2.4, "R")]),
 (34, "NOT THE COFFEE", ["THE SILENT", "SUBSCRIPTION"], "THE PLAN. THE EXTRA LINE.", [("x", "COFFEE", 0.3, "L"), ("ok", "THE PLAN", 1.5, "R")]),
 (50, "CANCEL ONE", ["$95 BILL", "= $1,140", "A YEAR"], "", [("coin", "$95", 0.4, "L"), ("num", "$1,140", 1.6, "R")]),
 (66, "SAME DAY", ["MOVE IT TO", "SAVINGS"], "SO YOU NEVER SPEND THE RAISE", [("tag", "CANCEL", 0.4, "L"), ("tag", "SAVE IT", 1.6, "R")]),
 (84, "DO IT MONTHLY", ["6 MONTHS,", "NO WILLPOWER"], "", [("bar", "6 MONTHS", 0.3, "T")]),
 (98, "SMALL JOYS", ["ARE FINE.", "SILENT BILLS", "ARE NOT."], "", [("ok", "JOYS", 0.4, "L"), ("x", "SILENT", 1.4, "R")]),
 CTA(107)])
CFG["29-1"] = dict(figs="two", names=("YOU", "BUYER"), scenes=[
 (0, "CLOSING TIP", ["ASK WHAT IF", "THEY DO", "NOTHING"], "", [("bub", "WE'LL THINK ABOUT IT", 0, "R"), ("clk", "NEXT QUARTER", 0, "C")]),
 (7, "BEFORE YOU PITCH", ["MAKE WAITING", "COST", "SOMETHING"], "", [("coin", "COST OF WAITING", 0.4, "C")]),
 (24, "ASK THIS", ["WHAT IF", "NOTHING", "CHANGES?"], "BY NEXT QUARTER", [("q", "", 0.3, "R"), ("bub", "WHAT IF NOTHING CHANGES?", 0.5, "L")]),
 (36, "THEN LISTEN", ["THEIR WORDS", "WEIGH MORE", "THAN SLIDES"], "", [("bub", "IT COSTS US...", 0.5, "R")]),
 (49, "NEXT QUESTION", ["WHAT DOES IT", "COST EACH", "MONTH?"], "", [("num", "$8,000", 0.6, "C")]),
 (57, "WRITE IT DOWN", ["WHERE THEY", "CAN SEE IT"], "", [("tag", "$8,000 / MONTH", 0.4, "C")]),
 (67, "NOW YOUR PRICE", ["IS THE", "SMALLER", "COST"], "", [("tag", "WAITING $8,000", 0.3, "L"), ("tag", "PRICE $2,000", 1.5, "R")]),
 (81, "NOTHING WOULD CHANGE?", ["NOT A", "PROBLEM", "YET"], "THANK THEM AND MOVE ON", [("x", "", 0.4, "C")]),
 (100, "A BUYER WHO FEELS IT", ["STOPS ASKING", "FOR MORE", "TIME"], "", [("ok", "READY", 0.5, "C")]),
 CTA(113)])
CFG["29-2"] = dict(figs="two", names=("YOU", "BUYER"), scenes=[
 (0, "CUSTOMER DOUBTS", ["AGREE FIRST.", "THEN ONE", "PROOF."], "", [("bub", "I'M NOT SURE...", 0, "R"), ("ok", "FAIR", 0, "L")]),
 (6, "ANSWER DOUBTS", ["FAST"], "", [("clk", "10 SEC", 0.3, "C")]),
 (17, "START BY AGREEING", ["THE DOUBT", "IS FAIR"], "", [("ok", "FAIR", 0.4, "C")]),
 (25, "ARGUING", ["MAKES THEM", "DIG IN"], "", [("x", "ARGUING", 0.4, "C")]),
 (31, "SAY THIS", ["THAT IS A", "FAIR WORRY"], "THEN GIVE ONE EXAMPLE", [("bub", "FAIR WORRY", 0.3, "L"), ("bub", "A CUSTOMER LIKE YOU", 1.8, "L2")]),
 (47, "ONE EXAMPLE", ["REAL NUMBER", "REAL", "TIMELINE"], "", [("tag", "42% FASTER", 0.4, "L"), ("tag", "IN 3 WEEKS", 1.6, "R")]),
 (60, "ONE PROOF", ["BEATS TEN", "CLAIMS"], "", [("ok", "ONE", 0.4, "L"), ("x", "TEN", 1.4, "R")]),
 (66, "A STORY", ["BEATS A", "PROMISE"], "", [("star", "", 0.4, "C")]),
 (76, "THEN STOP", ["TALKING"], "LET THE DOUBT BREATHE", [("clk", "SILENCE", 0.4, "C")]),
 (85, "STILL UNSURE?", ["ASK WHAT", "FEELS SAFE"], "", [("q", "", 0.4, "R")]),
 (97, "ANSWER", ["ONLY THAT", "ONE THING"], "", [("ok", "SAFE", 0.4, "C")]),
 CTA(103)])
CFG["29-3"] = dict(figs="one", names=("YOU",), scenes=[
 (0, "MONEY MINDSET", ["STOP BUYING", "TO LOOK", "SUCCESSFUL"], "", [("coin", "$500 / MONTH", 0, "C"), ("x", "", 0, "T")]),
 (6, "FREEDOM", ["OR A PICTURE", "OF FREEDOM?"], "", [("q", "", 0.4, "C")]),
 (28, "A CAR PAYMENT", ["$500 / MONTH", "= $6,000", "A YEAR"], "", [("num", "$6,000", 0.5, "C")]),
 (42, "IT ONLY", ["IMPRESSES", "STRANGERS"], "", [("x", "", 0.4, "C")]),
 (47, "THE SAME $6,000", ["IN AN INDEX", "FUND"], "", [("coin", "$6,000", 0.4, "C")]),
 (55, "GROWS INTO", ["REAL INCOME", "WHILE YOU", "SLEEP"], "", [("bar", "GROWING", 0.3, "T")]),
 (67, "BUY ASSETS FIRST", ["APPEARANCES", "LAST"], "", [("tag", "ASSETS", 0.3, "L"), ("tag", "LOOKS", 1.6, "R")]),
 (74, "BEFORE A BIG BUY", ["WAIT", "THIRTY DAYS"], "", [("cal", "DAY 1|DAY 30", 0.4, "T")]),
 (82, "ASK YOURSELF", ["WHO AM I", "TRYING TO", "IMPRESS?"], "", [("q", "", 0.4, "R")]),
 (89, "RICH LOOKS", ["QUIET"], "THE MONEY IS WORKING", [("ok", "WORKING", 0.4, "C")]),
 (99, "SEE YOU TOMORROW", ["FOLLOW FOR", "MORE MONEY", "RULES"], "", [("star", "", 0.3, "C")])])
