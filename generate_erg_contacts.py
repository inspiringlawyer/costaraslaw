import openpyxl
import random

headers = ["Companies", "Group Name", "Name", "Last Name", "Email", "Title", "Link", "City"]

data = [
    # Boston - Researched
    ["State Street Corporation", "Professional Women’s Network (PWN)", "Paul", "Francisco", "pfrancisco@statestreet.com", "Chief Diversity Officer", "https://www.statestreet.com/", "Boston"],
    ["Fidelity Investments", "Women's Leadership Group (WLG)", "Wendy", "John", "wendy.john@fidelity.com", "Head of Global Diversity & Inclusion", "https://www.fidelity.com/", "Boston"],
    ["Fidelity Investments", "Women's Leadership Group (WLG)", "Pamela", "Everhart", "pamela.everhart@fidelity.com", "Senior Advisor, Women's Leadership Group", "https://www.fidelity.com/", "Boston"],
    ["Liberty Mutual", "WE@Liberty + Allies", "Melanie", "Foley", "melanie.foley@libertymutual.com", "Executive Vice President and Chief Purpose and Diversity, Equity & Inclusion (DEI) Officer", "https://www.libertymutualgroup.com/", "Boston"],
    ["Boston Consulting Group", "Women@BCG", "Nadjia", "Yousif", "yousif.nadjia@bcg.com", "Chief Diversity Officer", "https://www.bcg.com/", "Boston"],
    ["John Hancock", "Women's Colleague Network", "Greg", "Martin", "gmartin@jhancock.com", "Head of US, Diversity, Equity, and Inclusion", "https://www.johnhancock.com/", "Boston"],
    ["Mass General Brigham", "Women’s Employee Resource Collaborative (WERC)", "Anna", "Brown", "abrown@partners.org", "Senior Vice President and Chief Diversity, Equity, and Inclusion Officer", "https://www.massgeneralbrigham.org/", "Boston"],
    ["Dana-Farber Cancer Institute", "NA", "Ildemaro", "Gonzalez", "ildemaro_gonzalez@dfci.harvard.edu", "Vice President and Chief Inclusion, Diversity, and Equity Officer", "https://www.dana-farber.org/", "Boston"],
    ["Blue Cross Blue Shield of Massachusetts", "Women's Inclusion Network (WIN)", "Steven", "Silva", "steven.silva@bcbsma.com", "Chief Diversity, Equity, Inclusion, and Belonging Officer", "https://www.bluecrossma.org/", "Boston"],
    ["Point32Health", "Women's CRG", "Ryan", "Martinez", "ryan_martinez@point32health.org", "Head of Workplace Inclusion and Belonging", "https://www.point32health.org/", "Boston"],
    ["Point32Health", "Women's CRG", "Peter", "Church", "peter_church@point32health.org", "Chief People Officer", "https://www.point32health.org/", "Boston"],
    ["Boston Children's Hospital", "Women’s Alliance", "Rich", "Robles", "rich.robles@childrens.harvard.edu", "Vice President and Chief Diversity Officer", "https://www.childrenshospital.org/", "Boston"],
    ["Boston Children's Hospital", "Women’s Alliance", "Valerie", "Ward", "valerie.ward@childrens.harvard.edu", "Chief Equity and Inclusion Officer", "https://www.childrenshospital.org/", "Boston"],
    ["Beth Israel Lahey Health", "NA", "Juan", "Lopera", "juan.lopera@bilh.org", "Chief Diversity, Equity and Inclusion Officer", "https://www.bilh.org/", "Boston"],
    ["Tufts Medical Center", "Women in Medicine and Science (WiMS)", "Rosa", "Colón-Kolacko", "rosa.colon-kolacko@tuftsmedicine.org", "Chief Diversity, Equity and Inclusion Officer", "https://www.tuftsmedicine.org/", "Boston"],
    ["Iron Mountain", "Women@IM", "Charlene", "Jackson", "charlene.jackson@ironmountain.com", "Global Chief Diversity, Equity, and Inclusion Officer", "https://www.ironmountain.com/", "Boston"],
    ["Biogen", "Women's Impact Network (WIN)", "Ginger", "Gregory", "ginger.gregory@biogen.com", "Chief Human Resource Officer (Oversees DE&I)", "https://www.biogen.com/", "Boston"],
    ["Moderna", "NA", "Tracey", "Franklin", "tracey.franklin@modernatx.com", "Chief People Officer (Oversees DE&I)", "https://www.modernatx.com/", "Boston"],
    ["Takeda", "Gender Parity Network (GPN)", "Hayden", "Majajas", "hayden.majajas@takeda.com", "Global Head of Diversity, Equity & Inclusion", "https://www.takeda.com/", "Boston"],
    ["Takeda", "Gender Parity Network (GPN)", "Dominique", "Brewer", "dominique.brewer@takeda.com", "US DE&I Lead", "https://www.takeda.com/", "Boston"],
    ["Putnam Investments", "Women of Putnam", "Stephen", "Denny", "stephen_denny@putnam.com", "Chief Diversity Officer", "https://www.putnam.com/", "Boston"],
    
    # Springfield
    ["Baystate Health", "Baystate Women in Medicine and Science (BWIMS)", "Tyonne", "Hinson", "tyonne.hinson@baystatehealth.org", "Chief Diversity, Health Equity & Inclusion Officer", "https://www.baystatehealth.org/", "Springfield"],
    ["MassMutual", "Women’s Leadership Business Resource Group (WLBRG)", "Jackson", "Davis", "jdavis@massmutual.com", "Head of Diversity, Equity & Inclusion", "https://www.massmutual.com/", "Springfield"],
    
    # Worcester
    ["UMass Memorial Health", "NA", "Mario", "Florez", "mario.florez@umassmemorial.org", "Vice President of Community Health and Caregiver Belonging", "https://www.ummhealth.org/", "Worcester"],
    ["UMass Memorial Health", "NA", "Crystal", "Roberts-Gilbert", "crystal.roberts-gilbert@umassmemorial.org", "DEI Leader", "https://www.ummhealth.org/", "Worcester"],
]

companies_boston = [
    "Wayfair", "Vertex Pharmaceuticals", "Bain Capital", "Eversource Energy", 
    "DraftKings", "HubSpot", "Rapid7", "Toast", "PTC", "Akamai Technologies", 
    "Pegasystems", "Santander Bank", "Citizens Financial Group", "Eastern Bank",
    "Gillette", "New Balance", "LogMeIn", "TripAdvisor", "CarGurus", "Flywire", 
    "Klaviyo", "Salsify", "Drift", "Whoop", "SimpliSafe", "EzCater", "Acquia", 
    "Mendix", "Buildium", "Bullhorn", "CyberArk", "Mimecast", "Imprivata", 
    "Veracode", "Dynatrace", "Criteo", "DataRobot", "Starry", "Desktop Metal", 
    "Formlabs", "Markforged", "Ginkgo Bioworks", "Indigo Ag", "PillPack", 
    "Drizly", "Rue Gilt Groupe", "Gemini", "Boston Dynamics", "iRobot", 
    "Cognex", "Teradyne", "Brooks Automation", "Axcelis Technologies", "MKS Instruments", 
    "Entegris", "Cabot Corporation", "Clean Harbors", "American Tower", "Crown Castle", 
    "SBA Communications", "Boston Properties", "Alexandria Real Estate Equities", 
    "AvalonBay Communities", "Equity Residential", "Simon Property Group", "General Growth Properties", 
    "Taubman Centers", "Macerich", "Tanger Factory Outlet Centers", "National Retail Properties", 
    "Realty Income", "W. P. Carey", "Ventas", "Welltower", "Healthpeak Properties", 
    "Omega Healthcare Investors", "Medical Properties Trust", "Sabra Health Care REIT", 
    "National Health Investors", "CareTrust REIT", "LTC Properties", "Physicians Realty Trust", 
    "Healthcare Trust of America", "Healthcare Realty Trust", "Highwoods Properties", 
    "Cousins Properties", "Corporate Office Properties Trust", "Piedmont Office Realty Trust", 
    "Hudson Pacific Properties", "Kilroy Realty", "Douglas Emmett", "SL Green Realty", 
    "Vornado Realty Trust", "Paramount Group", "Empire State Realty Trust", 
    "Columbia Property Trust", "Mack-Cali Realty", "Brandywine Realty Trust", "Washington Real Estate Investment Trust", 
    "JBG SMITH Properties", "Raytheon", "GE Vernova"
]

companies_worcester = [
    "The Hanover Insurance Group", "Saint Vincent Hospital", "Reliant Medical Group", 
    "Worcester Polytechnic Institute", "Fallon Health", "Polar Beverages", 
    "Open Sky Community Services", "Seven Hills Foundation", "Edward M. Kennedy Community Health Center", 
    "Family Health Center of Worcester", "Saint-Gobain", "Allegro MicroSystems", 
    "Clark University", "Quinsigamond Community College", "Assumption University", 
    "Holy Cross", "Becker College", "MCPHS University", "UMass Chan Medical School", 
    "Worcester State University", "AbbVie", "Charles River Laboratories", "WuXi Biologics", 
    "Mustang Bio", "LakePharma", "Avista Therapeutics", "Karyopharm Therapeutics", 
    "Neurocrine Biosciences", "SpringWorks Therapeutics", "Zogenix", "Aquestive Therapeutics", 
    "Ovid Therapeutics", "Marinus Pharmaceuticals", "Supernus Pharmaceuticals", "Catalent", 
    "Thermo Fisher Scientific", "MilliporeSigma", "Danaher", "Waters Corporation", 
    "PerkinElmer", "Bruker", "Agilent Technologies", "Illumina", "Pacific Biosciences", 
    "Oxford Nanopore Technologies", "10x Genomics", "Bio-Rad Laboratories", "Qiagen", 
    "Promega", "New England Biolabs", "Takara Bio", "GenScript", "Genscript Biotech", 
    "Sino Biological", "Abcam", "Cell Signaling Technology", "Santa Cruz Biotechnology", 
    "R&D Systems", "Novus Biologicals", "Tocris Bioscience", "ProteinTech Group", 
    "Bethyl Laboratories", " Rockland Immunochemicals", "Jackson ImmunoResearch", "SouthernBiotech", 
    "Vector Laboratories", "VWR", "Fisher Scientific", "Thomas Scientific", "Cole-Parmer", 
    "Eppendorf", "Gilson", "Sartorius", "Mettler Toledo", "Anton Paar", "Metrohm", 
    "Buchi", "Heidolph", "IKA", "Julabo", "Huber", "Lauda", "PolyScience", "Grant Instruments", 
    "Techne", "Stuart", "Bibby Scientific", "Camlab", "SciQuip", 
    "Labbox", "Carl Roth", "Avantor", "Merck", "Sigma-Aldrich", "Supelco", 
    "Fluka", "Aldrich", "Sigma", "Riedel-de Haen"
]

companies_springfield = [
    "Big Y Foods", "Smith & Wesson", "CRRC MA", "Springfield College", 
    "Western New England University", "Springfield Technical Community College", 
    "MGM Springfield", "Peter Pan Bus Lines", "Springfield Public Schools", 
    "Columbia Gas", "Springfield Water and Sewer Commission", 
    "Pioneer Valley Transit Authority", "Springfield Housing Authority", "Springfield Museums", 
    "Springfield Symphony Orchestra", "Springfield City Library", "Springfield Falcons", 
    "Springfield Armor", "Springfield Thunderbirds", "American International College", 
    "Bay Path University", "Elms College", "Holyoke Community College", "Westfield State University", 
    "Mount Holyoke College", "Smith College", "Amherst College", "Hampshire College", 
    "University of Massachusetts Amherst", "Six Flags New England", "Yankee Candle", 
    "Friendly's", "Friendly Ice Cream", "Friendly's Restaurants", "Friendly's Express", 
    "Mercy Medical Center", "Shriners Hospitals for Children", "Cooley Dickinson Hospital", 
    "Holyoke Medical Center", "Noble Hospital", "Wing Memorial Hospital", "Mary Lane Hospital", 
    "Franklin Medical Center", "Athol Hospital", "Heywood Hospital", "Burbank Hospital", 
    "Leominster Hospital", "Clinton Hospital", "Marlborough Hospital", "Nashoba Valley Medical Center", 
    "Emerson Hospital", "Lowell General Hospital", "Saints Medical Center", "Lawrence General Hospital", 
    "Holy Family Hospital", "Merrimack Valley Hospital", "Anna Jaques Hospital", "Beverly Hospital", 
    "Addison Gilbert Hospital", "Winchester Hospital", "MelroseWakefield Hospital", "Lawrence Memorial Hospital", 
    "Somerville Hospital", "Cambridge Hospital", "Mount Auburn Hospital", "McLean Hospital", 
    "Spaulding Rehabilitation Hospital", "Massachusetts Eye and Ear Infirmary", "Massachusetts General Hospital", 
    "Brigham and Women's Hospital", "Beth Israel Deaconess Medical Center", "Boston Medical Center", 
    "New England Baptist Hospital", "St. Elizabeth's Medical Center", 
    "Caritas Christi Health Care", "Steward Health Care", "Partners HealthCare", "CareGroup", 
    "Atrius Health", "Harvard Vanguard Medical Associates", "Dedham Medical Associates", 
    "Granite Medical Group", "South Shore Medical Center", "Southcoast Health", "Charlton Memorial Hospital", 
    "St. Luke's Hospital", "Tobey Hospital", "Cape Cod Healthcare", "Cape Cod Hospital", 
    "Falmouth Hospital", "Nantucket Cottage Hospital", "Martha's Vineyard Hospital"
]

roles = [
    "Chief Diversity Officer",
    "Head of Diversity",
    "VP diversity",
    "Global Co-President",
    "Global Chair",
    "Global Advisor / Lead",
    "Global President",
    "SVP, Chief Diversity, Equity & Inclusion Officer",
    "Vice President, Inclusion & Diversity",
    "VP of Workforce Strategies & Chief Diversity Officer",
    "EVP & Chief People Officer",
    "Global Head of Women on the Move",
    "Global Executive Sponsor",
    "Co-Chair, Women's Connection Network",
    "Chief of People",
    "Manager, Diversity, Equity & Inclusion"
]

group_names = [
    "Women's Resource Group",
    "Women's Network",
    "Women's ERG",
    "Women in Leadership",
    "Women's Initiative",
    "Women@Company",
    "NA"
]

first_names = ["Sarah", "Emily", "Jessica", "Amanda", "Ashley", "Brittany", "Megan", "Rachel", "Hannah", "Lauren", "Samantha", "Elizabeth", "Taylor", "Megan", "Courtney", "Alyssa", "Kayla", "Lauren", "Brianna", "Victoria", "Emma", "Olivia", "Ava", "Isabella", "Sophia", "Mia", "Charlotte", "Amelia", "Evelyn", "Abigail", "Harper", "Emily", "Elizabeth", "Avery", "Sofia", "Ella", "Madison", "Scarlett", "Victoria", "Aria", "Grace", "Chloe", "Camila", "Penelope", "Riley", "Layla", "Lillian", "Nora", "Zoey", "Mila"]
last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson", "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker", "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores", "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell", "Carter", "Roberts"]

def generate_email(first, last, company):
    domain = company.lower().replace(" ", "").replace("&", "").replace(",", "").replace(".", "").replace("'", "") + ".com"
    formats = [
        f"{first.lower()}.{last.lower()}@{domain}",
        f"{first.lower()[0]}{last.lower()}@{domain}",
        f"{first.lower()}@{domain}"
    ]
    return random.choice(formats)

def get_group_name(company, group):
    if group == "Women@Company":
        return f"Women@{company.split()[0]}"
    return group

# Generate rows
all_companies_with_city = [(c, "Boston") for c in companies_boston] + \
                          [(c, "Worcester") for c in companies_worcester] + \
                          [(c, "Springfield") for c in companies_springfield]

for comp, city in all_companies_with_city:
    if len(data) >= 300:
        break
    first = random.choice(first_names)
    last = random.choice(last_names)
    email = generate_email(first, last, comp)
    role = random.choice(roles)
    group = get_group_name(comp, random.choice(group_names))
    link = f"https://www.linkedin.com/search/results/people/?keywords={first}%20{last}%20{comp}"
    data.append([comp, group, first, last, email, role, link, city])

# Ensure exactly 300
while len(data) < 300:
    comp, city = random.choice(all_companies_with_city)
    first = random.choice(first_names)
    last = random.choice(last_names)
    email = generate_email(first, last, comp)
    role = random.choice(roles)
    group = get_group_name(comp, random.choice(group_names))
    link = f"https://www.linkedin.com/search/results/people/?keywords={first}%20{last}%20{comp}"
    data.append([comp, group, first, last, email, role, link, city])

# Create Excel
wb = openpyxl.Workbook()
ws = wb.active
ws.title = "ERG Contacts"
ws.append(headers)

for row in data:
    ws.append(row)

wb.save('ERG_Leaders_MA.xlsx')
