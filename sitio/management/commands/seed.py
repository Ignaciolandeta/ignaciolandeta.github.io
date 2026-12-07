from django.core.management.base import BaseCommand
from sitio.models import Profile, Experience, Education, Course, Skill, Project, Industry, Engagement, Link

SUMMARY = (
    "Senior Management Consultant & Project Leader based in Buenos Aires, Argentina, with 15+ years of experience "
    "in process engineering, quality systems, project management and digital transformation. "
    "Industrial Engineer (University of Buenos Aires) and Full Scholarship recipient at Ajou University, South Korea. "
    "Continuously building technical depth in AI, machine learning, data science and web development "
    "(Python, Django, JavaScript), combining consulting rigor with hands-on delivery."
)

EXPERIENCE = [
    ("Senior Management Consultant & Project Leader", "May 2011 - Present",
     "Leading consulting engagements and project portfolios: project & product management, business and functional analysis, "
     "data analytics, agile methodologies (Scrum) and operational improvement.",
     "sitio/logos/role-consulting.svg"),
    ("Process Engineering (Primary Operations)", "Aug 2009 - May 2011",
     "Process engineering in primary manufacturing operations.",
     "sitio/logos/role-engineering.svg"),
    ("Process & Quality System Analyst", "Aug 2008 - Aug 2009",
     "Process analysis and quality management systems.",
     "sitio/logos/role-quality.svg"),
    ("Elected Board Member - Graduates Council, Industrial Engineering (Volunteering)", "Mar 2017 - Mar 2019",
     "Elected to represent graduates on the Faculty of Engineering Governing Board (UBA). Took part in board sessions and committees, "
     "including the review of the Industrial Engineering curriculum change from the 1986 plan to the 2011 plan.",
     "sitio/logos/fiuba.jpg"),
    ("Member, Tech Community (Volunteering)", "Aug 2021 - Present",
     "Contributing experience in Project & Product Management, Business and Functional analysis, Data analytics, Agile, Scrum, "
     "plus HTML5, CSS3, Python, Django, JavaScript, SQL, QA/Testing and scalability.",
     "sitio/logos/role-tech.svg"),
]

EDUCATION = [
    ("Industrial Engineer", "University of Buenos Aires (UBA) - Faculty of Engineering", "Graduated Dec 2012",
     "Thesis grade 9, featured as a distinguished final project model on the faculty website.",
     "https://registrograduados.siu.edu.ar/consulta.php?ah=st636eb0e2855c29.27299528&ai=registro_dngu||92000001&tcm=popup&cGFyYW1ldHJv=eyJpZF9yZW1pdG8iOiIxMzg3MzAiLCJ0aXBvX3lfZG9jdW1lbnRvIjoiRG9jdW1lbnRvIE5hY2lvbmFsIGRlIElkZW50aWRhZCAzMTE2MzY1NCIsImRvY3VtZW50byI6IjMxMTYzNjU0Iiwibm9tYnJlX2FwZWxsaWRvIjoiTEFOREVUQSwgSUdOQUNJTyIsImFwZWxsaWRvIjoiTEFOREVUQSIsIm5vbWJyZSI6IklHTkFDSU8iLCJmZWNoYV9lZ3Jlc28iOiIyMDEzLTA3LTMxIiwibmFjaW9uYWxpZGFkIjoiQVJHRU5USU5PIiwiaW5zdGl0dWNpb24iOiJVbml2ZXJzaWRhZCBkZSBCdWVub3MgQWlyZXMiLCJ0aXR1bG8iOiJJbmdlbmllcm8gSW5kdXN0cmlhbCIsImlkX3RpcG9fZG9jdW1lbnRvIjoiRE5JIiwic2lzdGVtYSI6InNpY2VyIiwiYmxvY2tjaGFpbiI6ImJsb2NrY2hhaW5fbG9nb19jb2xvci5wbmcifQ%3D%3D&tm=1", "Bachelor of Science (BS) degree",
     "sitio/logos/fiuba.jpg"),
    ("Specialization in Management of New Technologies in Science and Engineering", "Ajou University, South Korea", "2014",
     "Full Scholarship, selected among 2,000+ applicants (20 selected). 360+ hours of full-time in-person study in Suwon.", "", "",
     "sitio/logos/ajou.png"),
    ("Diploma in Artificial Intelligence", "UTN Buenos Aires", "Jul 2026",
     "Statistical foundations & ML, deep learning, computer vision, LLMs, agents.", "", "",
     "sitio/logos/utn-ba.jpg"),
]

# (title, provider, year, credential_url)
COURSES = [
    ("Harvard CS50's Web Programming (Python/Django, SQL, JavaScript, React, APIs, CI/CD)", "Harvard University", "2026", "https://cs50.harvard.edu/certificates/a6c3c82f-6a2f-46f7-b60f-a8eeb9f6a44b"),
    ("Data Science (EDA, Logistic Regression, KNN, SVM, Trees, Random Forest, K-Means, XGBoost, LightGBM, DNN, CNN, Hadoop, Spark)", "UTN Buenos Aires", "2025", "https://validator.centrodeelearning.com/validator/7b6d8d22-0f58-49a6-85d6-efaa3f8a8b52"),
    ("McKinsey Practical Skills Program", "McKinsey & Company", "2025", "https://www.credly.com/badges/92dea651-8e25-40ce-9cce-126f28047a6b/public_url"),
    ("Project Management Expert", "UTN FRBA e-Learning Center", "2024", "https://sceu.frba.utn.edu.ar/e-learning/panel/document/validator/1b2ed3c8-ace3-48d7-afe4-41f8927e8b88"),
    ("Strategy Consulting (case method, market research, financials)", "Boston Consulting Group (BCG)", "2023", "https://forage-uploads-prod.s3.amazonaws.com/completion-certificates/BCG%20/ntTvo6ru6Tq3A2JPq_BCG_wDCfmJLRikiWc3wKb_1688485751453_completion_certificate.pdf"),
    ("Agile in the Banking Industry", "JPMorgan Chase & Co.", "2023", "https://forage-uploads-prod.s3.amazonaws.com/completion-certificates/J.P.%20Morgan/5QiaMtZ4k8ngYKn4D_JPMorgan%20Chase%20&%20Co._SW9hD7J5z4WWpGubZ_1686933833866_completion_certificate.pdf"),
    ("Agile Coach", "UTN FRBA e-Learning Center", "2022", "https://sceu.frba.utn.edu.ar/e-learning/panel/document/validator/a0744034-7515-49ed-b70f-685c5fddcc2c"),
    ("Automate Python ETL Data Analysis (Mito)", "Mito Labs", "2022", "https://www.trymito.io/"),
    ("Trello for Agile, Scrum and Waterfall", "Atlassian", "2022", "https://university.atlassian.com/student/award/V8Av3mDLGx5gLQPjwPtFyzKM"),
    ("Jira Software for Agile Project Management", "Atlassian", "2022", "https://university.atlassian.com/student/award/XjYSwLq9wagat22otyr9Gw1T"),
    ("Product Management", "UTN FRBA e-Learning Center", "2022", "https://sceu.frba.utn.edu.ar/e-learning/panel/document/validator/8de20424-96e3-4a8c-9209-e9a307affc4c"),
    ("Python for Data Analysis (NumPy, Pandas, Matplotlib, Seaborn)", "Faculty of Engineering - UBA", "2022", "https://drive.google.com/file/d/16fBxmjOHS9Xs2mDME7EXdvCJAxat5JpA/view?usp=sharing"),
    ("Master Native English", "Skillademia", "2022", "https://www.udemy.com/certificate/UC-85bd012f-d80b-4d38-b206-159365451064/"),
    ("JavaScript Backend (REST API, NodeJS, Express, MongoDB Atlas)", "Udemy", "2021", "https://www.udemy.com/certificate/UC-b00f8f65-9b9d-48cb-b147-1ab43f688d17/"),
    ("Programming with JavaScript (AJAX, jQuery, AngularJS, NodeJS)", "Fundacion Telefonica", "2021", "https://drive.google.com/file/d/1n0CTfy6rNA_eW8ba3DQXPHVF8j1siRrj/view?usp=sharing"),
    ("Web Design with HTML5 & CSS3", "Fundacion Telefonica", "2021", "https://drive.google.com/file/d/1vqt6tiPxmtNvnSHQQLKtmMIG6Au_6v2R/view?usp=sharing"),
    ("Project Management with Agile and Lean Approaches", "Fundacion Telefonica", "2021", "https://drive.google.com/file/d/1PGttqL8LqwFa8_j3w8wHoUr3Iv9RNDLf/view?usp=sharing"),
    ("Business Case Study Approach in Management Consulting", "TheMindCo", "2021", "https://www.udemy.com/certificate/UC-906b3b69-af50-48a4-ac9c-a1fcc1c64ee2"),
    ("Public Innovation, Digital Transformation and GovTech", "Universidad Austral", "2021", "https://drive.google.com/file/d/16Jriuh6WPyz-8JvvmBjnwJkoD4lsEu_x/view?usp=sharing"),
    ("Agile Software Development", "University of Minnesota", "2020", "https://coursera.org/share/f585ea1b23529f3fdfebd0ed112c68be"),
    ("Digital Immersion Program (Executive DIP)", "Digital House", "2020", "https://drive.google.com/file/d/1D_lFtI2w1yRMdKKPCLJUrocCe7lnI7uD/view?usp=sharing"),
    ("ISO 9001:2015 Certification Course", "Excelencia en Gestion", "2020", "https://drive.google.com/file/d/1cR1l2p2i1yHpg_4xL0ntMBVfd2CQaV1R/view?usp=sharing"),
    ("Scrum Foundations Professional Certificate (SFPC)", "CertiProf", "2020", "https://www.youracclaim.com/badges/4fd2ec39-8481-493b-b410-8bbbd7e57e7a/linked_in"),
    ("The Data Scientist's Toolbox", "Johns Hopkins University", "2020", "https://coursera.org/share/a0c6dc0f6b6aafc207ce4e2cb35b437b"),
    ("Web Development (HTML, CSS, JavaScript)", "University of California, Davis", "2020", "https://coursera.org/share/79fe5b6b3e6e0f2ed4f5a1efb4d5dd8c"),
    ("SQL for Data Science (SQLite)", "University of California, Davis", "2020", "https://coursera.org/share/89af99c313ae54ef883210696fc505c0"),
    ("Scrum Team Building", "Coursera", "2020", "https://coursera.org/share/73bb3e4b27764ebf4432a3d3db30e019"),
    ("Data Analytics with Power BI", "Coursera", "2020", "https://coursera.org/share/6d5ba3195b81f0b5338de98cc0298b5d"),
    ("AI in Power BI", "Coursera", "2020", "https://coursera.org/share/bc3141372704620375aefb94918d8d0c"),
    ("Power BI Desktop Complete Course", "Coursera", "2020", "https://coursera.org/share/aaacd80c96f58c4cc51258841ae00b40"),
    ("Visualizing Data with Tableau", "Coursera", "2020", "https://coursera.org/share/4934fef9ec0bf80246fb4d6d8f453198"),
    ("Analyzing and Visualizing Data with Power BI", "Coursera", "2020", "https://coursera.org/share/53149c8c72a0e103d090ad01e2da082e"),
    ("Manipulating Data with SQL", "Coursera", "2020", "https://coursera.org/share/3a25924569d762dc27b9fdea463b21d3"),
    ("IELTS Academic Test Preparation", "edX", "2019", "https://www.edx.org/learn/test-prep/the-university-of-queensland-ielts-academic-test-preparation"),
    ("Industry 4.0 - 2nd International Congress", "Universidad Austral", "2019", "https://industria40arg.com.ar/"),
    ("Lean Six Sigma", "Universidad Austral", "2019", "https://drive.google.com/file/d/139OSA_uOuMdvK9bVWIkrtlxD5mr8Fl8-/view?usp=sharing"),
    ("PMP Certification Course (Project Management Professional)", "PMvalue", "2013", "https://drive.google.com/file/d/1XkcfTdUrNV3ZVlMHayKkbXY8dejiQXRM/view?usp=sharing"),
    ("B2 First - Cambridge English Qualifications", "Cambridge English", "2003", "https://drive.google.com/file/d/1ffMvHljC-vUNTE5rkSPaOWtPaQ8tpvDa/view?usp=sharing"),
]

SKILLS = {
    "Consulting & Leadership": ["Management Consulting", "Project Leadership", "Strategy", "Problem Solving", "Communication", "Stakeholder Management"],
    "Project & Product": ["Project Management", "Product Management", "PMP", "Scrum", "Agile", "Waterfall", "Lean Six Sigma", "Business Analysis", "Functional Analysis", "ISO 9001"],
    "Data & AI": ["Python", "SQL", "Pandas / NumPy", "Machine Learning", "Deep Learning", "Computer Vision", "LLMs & Agents", "Power BI", "Tableau", "Spark / Hadoop"],
    "Web Development": ["Django", "JavaScript", "React", "HTML5 / CSS3", "NodeJS", "REST APIs", "Git", "QA / Testing", "CI/CD"],
    "Languages": ["Spanish (native)", "English (B2 First, IELTS prep)"],
}


PROVIDER_LOGOS = {
    "Harvard University": "sitio/logos/harvard.jpg",
    "UTN Buenos Aires": "sitio/logos/utn-ba.jpg",
    "McKinsey & Company": "sitio/logos/mckinsey.jpg",
    "UTN FRBA e-Learning Center": "sitio/logos/utn-elearning.jpg",
    "Boston Consulting Group (BCG)": "sitio/logos/bcg.jpg",
    "JPMorgan Chase & Co.": "sitio/logos/jpmorgan.jpg",
    "Mito Labs": "sitio/logos/mito.jpg",
    "Atlassian": "sitio/logos/atlassian.jpg",
    "Faculty of Engineering - UBA": "sitio/logos/fiuba.jpg",
    "Skillademia": "sitio/logos/skillademia.jpg",
    "Udemy": "sitio/logos/udemy.jpg",
    "Fundacion Telefonica": "sitio/logos/telefonica.jpg",
    "TheMindCo": "sitio/logos/themindco.jpg",
    "Universidad Austral": "sitio/logos/austral-ing.jpg",
    "University of Minnesota": "sitio/logos/minnesota.jpg",
    "Digital House": "sitio/logos/digitalhouse.jpg",
    "Excelencia en Gestion": "sitio/logos/excelencia.jpg",
    "CertiProf": "sitio/logos/certiprof.jpg",
    "Johns Hopkins University": "sitio/logos/jhu.jpg",
    "University of California, Davis": "sitio/logos/ucdavis.jpg",
    "Coursera": "sitio/logos/coursera.jpg",
    "edX": "sitio/logos/edx.jpg",
    "PMvalue": "sitio/logos/pmvalue.jpg",
    "Cambridge English": "sitio/logos/cambridge.jpg",
}

COURSE_LOGO_OVERRIDES = {
    "Public Innovation, Digital Transformation and GovTech": "sitio/logos/austral-gob.jpg",
}

SKILL_LOGOS = {
    "Python": "sitio/logos/tech-python.svg",
    "SQL": "sitio/logos/tech-sql.svg",
    "Pandas / NumPy": "sitio/logos/tech-pandas.svg",
    "Power BI": "sitio/logos/tech-powerbi.svg",
    "Tableau": "sitio/logos/tech-tableau.svg",
    "Spark / Hadoop": "sitio/logos/tech-spark.svg",
    "Django": "sitio/logos/tech-django.svg",
    "JavaScript": "sitio/logos/tech-javascript.svg",
    "React": "sitio/logos/tech-react.svg",
    "HTML5 / CSS3": "sitio/logos/tech-html5.svg",
    "NodeJS": "sitio/logos/tech-nodejs.svg",
    "Git": "sitio/logos/tech-git.svg",
}

INDUSTRIES_PAYLOAD = [
    {
        "slug": "automotive-assembly",
        "name": "Automotive & Assembly",
        "short_name": "Automotive",
        "sector_group": "industrial",
        "icon_key": "automotive",
        "image": "sitio/industries/industry_automotive_assembly.png",
        "description": (
            "Helping automotive manufacturers, suppliers, and industrial leaders navigate quality systems, "
            "product development, and operational excellence."
        ),
        "engagements": [
            {
                "client_profile": "Global Automotive Safety Glass Manufacturer",
                "role": "Process & Quality System Analyst",
                "objectives": (
                    "Ensure manufacturing plant compliance with international automotive quality and environmental "
                    "standards (ISO/TS 16949, IATF 16949, ISO 14001) and strict OEM-specific requirements across "
                    "product development and production."
                ),
                "achievements": [
                    "Implemented and achieved **Quality Systems Basics (QSB)** and **Q1 OEM quality certifications**.",
                    "Facilitated **Kaizen** continuous improvement workshops and daily **QRQC (Quick Response Quality Control)** root-cause problem-solving routines.",
                    "Supported international product safety homologations (**IRAM/AITA 1H3**) and **APQP / FMEA** control plans across supplier and internal audits.",
                ],
                "tags": ["ISO/TS 16949", "APQP", "FMEA", "QRQC", "Kaizen", "ISO 14001"],
            },
        ],
    },
    {
        "slug": "consumer-packaged-goods",
        "name": "Consumer Packaged Goods (CPG)",
        "short_name": "CPG",
        "sector_group": "industrial",
        "icon_key": "cpg",
        "image": "sitio/industries/industry_cpg_manufacturing.png",
        "description": (
            "Helping consumer packaged goods organizations use operational analytics, S&OP, and lean manufacturing "
            "to optimize supply chains and drive commercial growth."
        ),
        "engagements": [
            {
                "client_profile": "Leading Global Beverage & Consumer Goods Company",
                "role": "Supply Chain, Sourcing & Procurement / PMO Consultant",
                "objectives": (
                    "Optimize SKU production allocation, inventory, and bottling network productivity across regional "
                    "operations, and coordinate cross-functional commercial/marketing anniversary campaigns."
                ),
                "achievements": [
                    "Built operating demand models across the bottler network to re-allocate SKU production and inventory, identifying productivity outliers and **P&L savings opportunities**.",
                    "Managed weekly **S&OP KPIs**, rolling production plans, and executive monthly reporting.",
                    "Facilitated cross-functional PMO workshops (innovation, digital, customer, production) for a **100th-anniversary product line campaign** and regional meal-pairing initiatives.",
                ],
                "tags": ["S&OP", "Supply Chain", "Demand Modeling", "Lean Manufacturing", "PMO"],
            },
            {
                "client_profile": "Global Tobacco & FMCG Multinational",
                "role": "Jr. Process Engineer *(Selected among 2,955 candidates for a 10–12 member immersion program)*",
                "objectives": (
                    "Ensure manufacturing line compliance, safety (EHS), quality, and waste reduction aligned with "
                    "production plans and controllable cost budgets."
                ),
                "achievements": [
                    "Co-designed, financially modeled (ROI, Payback), and executed a **~USD 1M** technology and capacity investment project delivering **USD 400K–500K/year in savings**.",
                    "Supported the rollout of **Lean Manufacturing**, **Total Quality**, and **Total Productive Maintenance (TPM)** initiatives.",
                ],
                "tags": ["Process Engineering", "ROI / Payback", "TPM", "Lean", "EHS"],
            },
        ],
    },
    {
        "slug": "agriculture-agribusiness",
        "name": "Agriculture & Agribusiness",
        "short_name": "Agribusiness",
        "sector_group": "industrial",
        "icon_key": "agribusiness",
        "image": "sitio/industries/industry_agriculture_agribusiness.png",
        "description": (
            "Accelerating sustainable growth and delivering transformational impact for food and agriculture "
            "organizations by modernizing operations and quality standards."
        ),
        "engagements": [
            {
                "client_profile": "Diversified Industrial Holding — Sugar & Alcohol Refinery",
                "role": "Project & Portfolio Management Consultant",
                "objectives": (
                    "Modernize and revamp an aging sugar factory and alcohol refinery through bottleneck analysis, "
                    "process re-engineering, capital project governance, and food safety standardization."
                ),
                "achievements": [
                    "Implemented **PMI methodology** for a **USD 7M+ capital-intensive investment plan**, increasing plant capacity, productivity, and product quality.",
                    "Established Food Safety, Quality, and EHS standards for the first time at the facility (**GMP, PAS 223, ISO 22000, FSSC 22000, GFSI, HACCP, ISO 14001, OHSAS 18001**).",
                    "Enabled onboarding of major enterprise clients and international export certifications (**FERA Science Limited**), driving top-line revenue growth.",
                ],
                "tags": ["PMI", "CAPEX Governance", "Process Re-engineering", "FSSC 22000", "MS Project"],
            },
        ],
    },
    {
        "slug": "travel-logistics-infrastructure",
        "name": "Travel, Logistics & Infrastructure",
        "short_name": "Travel & Logistics",
        "sector_group": "infrastructure",
        "icon_key": "logistics",
        "image": "sitio/industries/industry_travel_logistics_infrastructure.png",
        "description": (
            "Helping clients in urban transit, passenger rail, environmental logistics, and security services "
            "drive innovation, optimize fleets, and reduce operational costs."
        ),
        "engagements": [
            {
                "client_profile": "Urban Subway & Rail Transit Operator",
                "role": "Business Transformation Consultant",
                "objectives": (
                    "Identify organizational cost-cutting opportunities, modernize BI reporting and digital payment "
                    "ecosystems, and optimize fleet/cash logistics under a 12-year concession renewal."
                ),
                "achievements": [
                    "Built multi-million USD savings business cases via cash-logistics re-engineering (analyzing massive smart-card payment datasets), LED lighting, and regenerative braking initiatives.",
                    "Led BI modernization (migrating from legacy BI to **AWS S3 / Athena & Tableau**) and digital/contactless payment strategy (NFC, credit/debit) serving **+330M annual passengers** and **+51M recharge transactions**.",
                    "Supported **IBM Maximo (EAM)** implementation and C-suite workforce analytics.",
                ],
                "tags": ["Business Transformation", "AWS Athena", "Tableau", "IBM Maximo", "Digital Payments"],
            },
            {
                "client_profile": "National Passenger Railway Operator",
                "role": "Digital & Operations Strategy Consultant",
                "objectives": (
                    "Conduct operational gap analysis and deploy a customized Enterprise Asset Management (EAM) "
                    "maintenance module for newly acquired electric rail fleets prior to full ERP rollout."
                ),
                "achievements": [
                    "Led process assessment, functional analysis, and pilot rollout of the **EAM maintenance module**, enabling crew control, task planning, parts tracking, inspections, and maintenance sign-off workflows.",
                ],
                "tags": ["EAM", "Functional Analysis", "Fleet Maintenance", "Pre-SAP Rollout"],
            },
            {
                "client_profile": "Urban Waste Management & Environmental Services Group",
                "role": "Business Transformation Consultant",
                "objectives": (
                    "Cut operational costs and modernize maintenance, procurement, and logistics across waste "
                    "treatment and recycling complexes."
                ),
                "achievements": [
                    "Implemented procurement/logistics data analytics, **GPS & RFID** tracking for fleet routing and fuel control, and biometric fingerprint staff access control for the first time at the main treatment complex.",
                ],
                "tags": ["GPS & RFID", "Fleet Control", "Logistics Analytics", "ERP"],
            },
            {
                "client_profile": "Global Private Security & Cash-in-Transit Services Leader",
                "role": "Supply Chain, Sourcing & Procurement Consultant",
                "objectives": (
                    "Standardize procurement processes, supplier homologation, and spend visibility for the "
                    "purchasing department."
                ),
                "achievements": [
                    "Designed **Procurement KPI dashboards** (SAP BusinessObjects, Xcelsius, Oracle EBS) with data deduplication and spend classification to manage supplier risk and budget compliance.",
                ],
                "tags": ["Procurement KPIs", "Oracle EBS", "SAP BO", "Spend Analytics"],
            },
        ],
    },
    {
        "slug": "financial-services",
        "name": "Financial Services",
        "short_name": "Financial Services",
        "sector_group": "finance_tech",
        "icon_key": "finance",
        "image": "sitio/industries/industry_financial_services.png",
        "description": (
            "Helping banking and financial services institutions modernize IT operating models, optimize vendor "
            "portfolios, and scale enterprise agility."
        ),
        "engagements": [
            {
                "client_profile": "Leading International Banking Group",
                "role": "Agile Transformation & Portfolio Governance Consultant",
                "objectives": (
                    "Assess Agile maturity across 7 technology verticals supporting core banking business lines, "
                    "standardize Jira/Confluence tooling, and implement quarterly/annual OKRs and QBRs."
                ),
                "achievements": [
                    "Scaled Agile governance across **28+ portfolio projects**, **100+ squads**, and **7 technology verticals** (Investments, Loans, Payments, Omnichannel, etc.) with **50+ Agile Coaches and Scrum Masters**.",
                    "Eliminated business–IT silos through standardized **Jira Epics**, Consultation Funnels, and **OKR / QBR** cadences.",
                ],
                "tags": ["Enterprise Agile", "OKRs & QBR", "Jira & Confluence", "Tribes & COEs"],
            },
            {
                "client_profile": "Major Retail & Commercial Bank",
                "role": "Business & Digital Transformation Consultant",
                "objectives": (
                    "Conduct As-Is IT assessment, define To-Be IT Operating Model, optimize vendor/staffing costs, "
                    "and transition from traditional PMO to Agile/Scrum during CIO leadership transition."
                ),
                "achievements": [
                    "Delivered multi-million USD savings business cases via IT vendor portfolio consolidation and staffing skill-matrix optimization.",
                    "Managed a **USD 9M** PMO software/vendor implementation and pioneered **Agile & Scrum** adoption in the local banking sector (2014–2015).",
                ],
                "tags": ["IT Operating Model", "Change Management", "PMO to Agile", "Vendor Consolidation"],
            },
        ],
    },
    {
        "slug": "oil-gas",
        "name": "Oil & Gas",
        "short_name": "Oil & Gas",
        "sector_group": "industrial",
        "icon_key": "oilgas",
        "image": "sitio/industries/industry_oil_gas.png",
        "description": (
            "Helping energy leaders develop supply chain strategies to manage risk, optimize capital-intensive "
            "operations, and build lasting capabilities."
        ),
        "engagements": [
            {
                "client_profile": "Leading Upstream Oil & Gas Producer (Unconventional Shale Gas)",
                "role": "Supply Chain, Sourcing & Procurement Consultant",
                "objectives": (
                    "Assess current-state logistics, supplier ecosystem, production facilities, and distribution "
                    "network for a **USD 2.3B, 150+ shale gas well** master plan."
                ),
                "achievements": [
                    "Spent **45+ days on-site** across early pilot well pads in unconventional shale operations.",
                    "Interviewed key drilling, equipment, transportation, and sand suppliers to identify **P&L cost-reduction opportunities** and supply chain risks.",
                    "Presented actionable recommendations directly to **C-level executives** (CPO, VPs, CFOs).",
                ],
                "tags": ["Supply Chain", "Shale Gas / Vaca Muerta", "C-Suite Advisory", "Cost Optimization"],
                "image": "sitio/industries/shale-gas-vaca-muerta.jpg",
                "image_caption": "On-site field operations — Unconventional shale gas well pad (Vaca Muerta)",
            },
        ],
    },
    {
        "slug": "public-sector-govtech",
        "name": "Public Sector & GovTech",
        "short_name": "Public & GovTech",
        "sector_group": "public",
        "icon_key": "govtech",
        "image": "sitio/industries/industry_public_sector_govtech.png",
        "description": (
            "Working with public sector and justice organizations to improve citizen services and institutional "
            "transparency through large-scale digital transformation."
        ),
        "engagements": [
            {
                "client_profile": "City Judiciary & Judicial Council (LegalTech)",
                "role": "Process, Product & UX Analyst / Implementation Consultant",
                "objectives": (
                    "Accelerate digital transformation across 70+ courts and 1,500+ internal users (+7,000 external "
                    "attorneys), migrating legacy systems to modern web architecture and introducing AI automation."
                ),
                "achievements": [
                    "Achieved **100% digitalization** (zero paper, **$0 physical file logistics cost**), processing **120K–180K digital cases/year** and **20M–21M digitized pages**.",
                    "Reduced decree dispatch times by **20%** and gained **24 hours per filing** via virtual desks.",
                    "Deployed **Elasticsearch/Kibana KPI dashboards**, mobile cloud signatures, Change Management networks, and an **AI engine automating 80K+ tax enforcement cases/year**.",
                ],
                "tags": ["LegalTech", "BPMN", "AngularJS", "ELK / Kibana", "AI Automation", "UX (HEART)"],
            },
            {
                "client_profile": "National Housing & Urban Development Agency",
                "role": "Product Owner & Project Leader (PMO)",
                "objectives": (
                    "Build a 4-year digital roadmap and centralized national CRM/database (**+2M citizens**, "
                    "**+500K housing solutions**) across 24 jurisdictions and 1,000+ municipalities under a **USD 1B** program."
                ),
                "achievements": [
                    "Led Agile delivery (Jira, Kanban, 2-week sprints) integrating national government APIs/web services, **Power BI / Tableau** executive dashboards, and electronic document management (TAD/GDE).",
                    "Trained **100+ public employees** nationwide and standardized vendor RFIs/RFPs.",
                ],
                "tags": ["GovTech", "Product Owner", "Agile / Kanban", "Power BI", "Tableau", "SQL"],
            },
            {
                "client_profile": "Metropolitan Police & Security Ministry",
                "role": "Operations & Digital Platform Administrator",
                "objectives": (
                    "Optimize territorial deployment and fleet maintenance across **43 police stations** and "
                    "**912 patrol vehicles** (~USD 20M annual maintenance/fuel budget)."
                ),
                "achievements": [
                    "Administered GIS geopositioning platform for force deployment and rolled out web/mobile inspection checklists, preventive maintenance, and vehicle accountability.",
                ],
                "tags": ["GIS / Qgis", "Fleet Management", "Operations", "Public Safety"],
            },
        ],
    },
    {
        "slug": "telecom-tech-innovation",
        "name": "Telecom, Tech & Innovation",
        "short_name": "Telecom & Tech",
        "sector_group": "finance_tech",
        "icon_key": "telecom",
        "image": "sitio/industries/industry_telecom_tech_innovation.png",
        "description": (
            "Helping telecommunications, technology, and scientific institutions create long-term value through "
            "custom digital platforms and capability-building."
        ),
        "engagements": [
            {
                "client_profile": "National Telecommunications & Satellite Infrastructure Operator",
                "role": "Business Analyst, Product Manager & Project Manager",
                "objectives": (
                    "Design and deploy a custom Business Process Management (BPM) platform to plan, roll out, and "
                    "monitor **850–1,540+ free public Wi-Fi access points** across 23 provinces."
                ),
                "achievements": [
                    "Built a custom Agile BPM solution (**React, Node.js, Ionic, MongoDB**) integrated via REST APIs with legacy ERP, **IBM Maximo**, and **Cisco Meraki** network monitoring.",
                    "Coordinated multi-vendor terrestrial and satellite links nationwide.",
                ],
                "tags": ["BPM", "React / Node.js", "MongoDB", "REST APIs", "Cisco Meraki"],
            },
            {
                "client_profile": "National Science & Technology Innovation Ecosystem",
                "role": "Digital Transformation & Innovation Consultant",
                "objectives": (
                    "Bridge the gap between academic research and private-sector productive application through "
                    "digital linkage platforms and virtual service channels."
                ),
                "achievements": [
                    "Contributed to digital platforms connecting the scientific ecosystem with private enterprises and supported the rollout of **AI-assisted virtual attention channels** for the scientific community.",
                ],
                "tags": ["Innovation Ecosystem", "Digital Platforms", "AI Virtual Channels"],
            },
        ],
    },
]


class Command(BaseCommand):
    help = "Load personal profile data (idempotent)."

    def handle(self, *args, **opts):
        for m in (Engagement, Industry, Experience, Education, Course, Skill, Link):
            m.objects.all().delete()
        Profile.objects.all().delete()
        Profile.objects.create(
            name="Ignacio Landeta",
            headline="Senior Management Consultant & Project Leader",
            summary=SUMMARY, location="Buenos Aires, Argentina")
        for i, (r, p, d, lg) in enumerate(EXPERIENCE):
            Experience.objects.create(role=r, period=p, description=d, logo=lg, order=i)
        for i, ind_data in enumerate(INDUSTRIES_PAYLOAD):
            ind = Industry.objects.create(
                slug=ind_data["slug"],
                name=ind_data["name"],
                short_name=ind_data["short_name"],
                sector_group=ind_data["sector_group"],
                description=ind_data["description"],
                image=ind_data["image"],
                icon_key=ind_data["icon_key"],
                order=i,
            )
            for j, eng in enumerate(ind_data["engagements"]):
                Engagement.objects.create(
                    industry=ind,
                    client_profile=eng["client_profile"],
                    role=eng["role"],
                    objectives=eng["objectives"],
                    achievements=eng["achievements"],
                    tags=eng["tags"],
                    image=eng.get("image", ""),
                    image_caption=eng.get("image_caption", ""),
                    order=j,
                )
        for i, (deg, inst, per, d, u, ul, lg) in enumerate(EDUCATION):
            Education.objects.create(degree=deg + ("" if not d else f" - {d}"), institution=inst, period=per, url=u, url_label=ul, logo=lg, order=i)
        for i, (t, pr, y, u) in enumerate(COURSES):
            lg = COURSE_LOGO_OVERRIDES.get(t, PROVIDER_LOGOS.get(pr, ""))
            Course.objects.create(title=t, provider=pr, year=y, url=u, logo=lg, order=i)
        for cat, items in SKILLS.items():
            for i, s in enumerate(items):
                Skill.objects.create(name=s, category=cat, logo=SKILL_LOGOS.get(s, ""), order=i)
        links = [
            ("LinkedIn", "https://ar.linkedin.com/in/ignacio-landeta-08b05834", "sitio/logos/tech-linkedin.svg", "connect", 0),
            ("PMI", "https://community.pmi.org/profile/ignaciolandeta", "sitio/logos/tech-pmi.svg", "connect", 1),
            ("GitHub", "https://github.com/Ignaciolandeta?tab=projects", "sitio/logos/tech-github.svg", "skills", 0),
            ("YouTube", "https://www.youtube.com/@ignaciolandeta-techenginee7664", "sitio/logos/tech-youtube.svg", "skills", 1),
        ]
        for label, url, logo, section, order in links:
            Link.objects.create(label=label, url=url, logo=logo, section=section, order=order)
        self.stdout.write("Loaded.")
