"""
Seed script – populates the SQLite database with:
  • Interest categories
  • Master programme Architecture (066 443)                              ← PDF 1  ✅
  • Master programme Building Sciences & Environment (066 444)           ← PDF 2  ✅
  • Master programme Data Science (066 645)                              ← PDF 3  ✅
  • Master programme Business Informatics (066 926)                      ← PDF 4  ✅
  • Master programme Logic and Artificial Intelligence (066 931)         ← PDF 5  ✅
  • Master programme Visual Computing (066 932)                          ← PDF 6  ✅
  • Master programme Media and Human-Centered Computing (066 935)        ← PDF 7  ✅
  • Master programme Medical Informatics (066 936)                       ← PDF 8  ✅
  • Master programme Software Engineering (066 937)                      ← PDF 9  ✅
  • Master programme Electrical Power Engineering (066 503)              ← PDF 10 ✅
  • Master programme Information and Communication Engineering (066 507) ← PDF 11 ✅
  • Master programme Microelectronics and Photonics (066 508)            ← PDF 12 ✅
  • Master programme Automation and Robotic Systems (066 515)            ← PDF 13 ✅
  • International Master Programme Cartography (066 200)                 ← PDF 14 ✅
  • Master programme Geodesy and Geoinformation (066 421)                 ← PDF 15 ✅
  • Master programme Materials Sciences (066 434)                          ← PDF 16 ✅
  • Master programme Biomedical Engineering (066 453)                      ← PDF 17 ✅
  • Master programme Digital Civil Engineering Science (066 522)            ← PDF 18 ✅
  • Master programme Embedded Computing Systems (066 525)                   ← PDF 19 ✅
  • Master programme Quantum Information Science and Technology (066 558)   ← PDF 20 ✅
  • Master programme Environmental Engineering (066 566)                    ← PDF 21 ✅
  • Master programme Computational Science and Engineering (066 646)        ← PDF 22 ✅
  • Master programme Mechanical Engineering (066 445)                       ← PDF 23 ✅
  • Master programme Manufacturing and Robotics (066 517)                    ← PDF 24 ✅
  • Master programme Technical Chemistry (066 490)                            ← PDF 25 ✅
  • Master programme Green Chemistry (066 652)                                ← PDF 26 ✅
  • Master programme Chemistry and Materials Technology (066 658)             ← PDF 27 ✅
  • Master programme Interdisciplinary Mathematics (066 393)                  ← PDF 28 ✅
  • Master programme Technical Mathematics (066 394)                          ← PDF 29 ✅
  • Master programme Statistics – Probability – Mathematics in Economics (066 395) ← PDF 30 ✅
  • Master programme Financial and Actuarial Mathematics (066 405)            ← PDF 31 ✅
  • Master programme Physical Energy and Measurement Engineering (066 460)    ← PDF 32 ✅
  • Master programme Technical Physics (066 461)                              ← PDF 33 ✅
  • Master programme Spatial Planning (066 440)                               ← PDF 34 ✅
  • Master programme Chemical and Process Engineering for Sustainable Production (066 473) ← PDF 35 ✅
  • Master programme Mechanical Engineering – Management (066 482)             ← PDF 36 ✅
  • Master programme Civil Engineering Science (066 505)                        ← PDF 37 ✅  🎉 ALL DONE

Run once:  python -m app.data.seed
Each new PDF upload → add a new programme block at the bottom.
"""

from app.database import SessionLocal, engine
from app import models

# ── Create all tables ─────────────────────────────────────────────────────────
models.Base.metadata.create_all(bind=engine)


# ── Interest definitions ──────────────────────────────────────────────────────
INTERESTS = [
    {"key": "design",         "label": "Design & Space",       "emoji": "✏️",  "description": "Form, space, aesthetics"},
    {"key": "technology",     "label": "Technology & Digital",  "emoji": "💻",  "description": "BIM, parametric, digital fabrication"},
    {"key": "history",        "label": "History & Heritage",    "emoji": "🏺",  "description": "Architectural history, conservation"},
    {"key": "urban",          "label": "Urban & Planning",      "emoji": "🏙️",  "description": "Cities, urban development"},
    {"key": "sustainability", "label": "Sustainability",         "emoji": "🌿",  "description": "Ecology, energy, materials"},
    {"key": "management",     "label": "Management",            "emoji": "📊",  "description": "Project management, real estate"},
    {"key": "art",            "label": "Art & Culture",         "emoji": "🎨",  "description": "Visual arts, exhibition design"},
]

# ── Architecture 066 443 modules ──────────────────────────────────────────────
ARCH_MODULES = [
    # ── Level 1 – Introductory ──────────────────────────────────────────────
    {"slug": "gebaeudelehre",  "name": "Building Theory & Planning Methods",             "ects": 10, "season": "W",  "level": 1, "tags": ["design", "management"],         "description": "Foundations of building theory, architectural typologies and planning methods."},
    {"slug": "gestaltungs",    "name": "Design Theory (Gestaltungslehre)",               "ects": 10, "season": "W",  "level": 1, "tags": ["design", "art"],                 "description": "Core principles of design, spatial composition and aesthetic theory."},
    {"slug": "emerging",       "name": "Emerging Fields in Architecture",                "ects": 10, "season": "W",  "level": 1, "tags": ["technology", "design"],           "description": "From fiction to architecture: emerging materials, extreme and adaptive architecture."},
    {"slug": "viskultur",      "name": "Visual Culture",                                 "ects": 10, "season": "W",  "level": 1, "tags": ["art", "history"],                 "description": "Contemporary culture, art as architectural concept, urban visual culture."},
    {"slug": "baugeschichte",  "name": "History of Architecture & Building Archaeology", "ects": 10, "season": "WS", "level": 1, "tags": ["history"],                       "description": "Building history, documentation methods and archaeological analysis."},
    {"slug": "hochbau_str",    "name": "Building Construction: Structure & Detail",      "ects": 10, "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Building methods, materials, costs, regulations and international context."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "digital_arch",   "name": "Digital Architecture",                           "ects": 10, "season": "WS", "level": 2, "tags": ["technology", "design"],           "description": "Dynamic simulation, information architecture and architectural morphology."},
    {"slug": "dig_prod",       "name": "Digital Design & Production",                    "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Geometry optimization, parametric modeling and digital fabrication methods."},
    {"slug": "logik_str",      "name": "Logics of Structure",                            "ects": 10, "season": "W",  "level": 2, "tags": ["technology"],                    "description": "Structural design methodologies, parametric optimization."},
    {"slug": "bldg_eco",       "name": "Building Ecology",                               "ects": 10, "season": "S",  "level": 2, "tags": ["sustainability"],                "description": "Eco-efficient building physics, design for all, protective ecology."},
    {"slug": "adv_physics",    "name": "Advanced Building Physics",                      "ects": 10, "season": "WS", "level": 2, "tags": ["sustainability", "technology"],   "description": "Thermal building performance, building ecology, scientific research."},
    {"slug": "art_hist",       "name": "History of Art & Architecture",                  "ects": 10, "season": "WS", "level": 2, "tags": ["history", "art"],                 "description": "Art history methods, seminar and workshop in history of art."},
    {"slug": "algo",           "name": "Algorithmic Planning & Analysis",                "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Programming for architects, algorithmic solutions, complex project analysis."},
    {"slug": "form_design",    "name": "Form * Design",                                  "ects": 10, "season": "W",  "level": 2, "tags": ["design", "art"],                 "description": "Form-giving processes, material and technology as conditions of form."},
    {"slug": "raumgest",       "name": "Spatial Design (Raumgestaltung)",                "ects": 10, "season": "W",  "level": 2, "tags": ["design", "art"],                 "description": "Space and shape, polytope studies, material experiments, light."},
    {"slug": "housing_core",   "name": "Housing",                                        "ects": 10, "season": "W",  "level": 2, "tags": ["urban", "design"],               "description": "Forms of housing, DNA of housing, future housing concepts."},
    {"slug": "meta_arch",      "name": "Meta-Architecture",                              "ects": 10, "season": "W",  "level": 2, "tags": ["design", "art"],                 "description": "Show, Substitute, Talk, Act – theoretical dimensions of architecture."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "metropolen",     "name": "Metropolitan Research",                          "ects": 10, "season": "W",  "level": 3, "tags": ["urban"],                         "description": "Off City studies, circular strategies, metropolitan lecture series."},
    {"slug": "territoriale",   "name": "Territorial Transformation",                     "ects": 10, "season": "S",  "level": 3, "tags": ["urban", "sustainability"],        "description": "Settlement typologies, infrastructure, landscape and territorial strategies."},
    {"slug": "proj_mgmt",      "name": "Project Management",                             "ects": 10, "season": "W",  "level": 3, "tags": ["management"],                    "description": "Systems engineering, project management and procurement law."},
    {"slug": "proj_dev",       "name": "Real Estate Development & Economics",            "ects": 10, "season": "WS", "level": 3, "tags": ["management"],                    "description": "Project development and real estate economics."},
    {"slug": "planungs",       "name": "Planning & Construction Management",             "ects": 10, "season": "W",  "level": 3, "tags": ["management"],                    "description": "Iterative architectural planning and complex project management."},
    {"slug": "denkmal",        "name": "Heritage Conservation",                          "ects": 10, "season": "WS", "level": 3, "tags": ["history"],                       "description": "Heritage theory, practices, adaptive reuse and heritage management."},
    {"slug": "landscape",      "name": "Landscape Architecture",                         "ects": 10, "season": "WS", "level": 3, "tags": ["urban", "sustainability"],        "description": "Open space, vegetation, architecture and landscape construction."},
    {"slug": "int_urban",      "name": "International Urban & Regional Development",     "ects": 10, "season": "S",  "level": 3, "tags": ["urban"],                         "description": "International urbanisation and integrated regional development."},
    {"slug": "cultural",       "name": "Cultural Spaces",                                "ects": 10, "season": "WS", "level": 3, "tags": ["art", "history"],                "description": "Research methods, cultural identity and comparative architecture research."},
    {"slug": "kunst_raum",     "name": "Art & Space (Kunst:Raum)",                       "ects": 10, "season": "S",  "level": 3, "tags": ["art"],                           "description": "Curatorial architecture, exhibition design and museology."},
    {"slug": "kunsttransfer",  "name": "Art Transfer",                                   "ects": 10, "season": "S",  "level": 3, "tags": ["art"],                           "description": "Art and public space, implementation methods, open artistic concepts."},
    {"slug": "lehmbau",        "name": "Earth Building (Lehmbau)",                       "ects": 10, "season": "WS", "level": 3, "tags": ["sustainability", "history"],      "description": "International earth building, clay construction workshop."},
    {"slug": "ressourcen",     "name": "Resource-Efficient Materialization",             "ects": 10, "season": "S",  "level": 3, "tags": ["sustainability"],                "description": "Resource-saving materials, highly efficient building concepts."},
    {"slug": "data_driven",    "name": "Data Driven Design for Social Infrastructure",   "ects": 10, "season": "W",  "level": 3, "tags": ["technology", "urban"],            "description": "Technology-driven and evidence-informed design for social infrastructure."},
    {"slug": "bildung",        "name": "Educational Landscapes",                         "ects": 10, "season": "S",  "level": 3, "tags": ["urban"],                         "description": "Educational landscapes, open knowledge, city as place of education."},
    {"slug": "urban_se",       "name": "Urban Design in Southeast Europe",               "ects": 10, "season": "W",  "level": 3, "tags": ["urban"],                         "description": "Urban development instruments, space and society, planning culture."},
    {"slug": "entwicklungs",   "name": "Development & Process Control",                  "ects": 10, "season": "W",  "level": 3, "tags": ["urban", "management"],            "description": "Urban development process steering, informal urban development."},
    {"slug": "dig_archit",     "name": "Digital Architectonics",                         "ects": 10, "season": "W",  "level": 3, "tags": ["technology", "history"],          "description": "Architecture and digitalization, mathematics and historical treatises."},
    {"slug": "exp_hochbau",    "name": "Experimental Building Construction",             "ects": 10, "season": "WS", "level": 3, "tags": ["technology"],                    "description": "Laboratory practice, membrane constructions and intelligent materials."},
    {"slug": "komm_design",    "name": "Communication Design & Visualization",           "ects": 10, "season": "WS", "level": 3, "tags": ["art", "design"],                 "description": "Visual identity, content structuring and architectural presentation."},
    {"slug": "wohnen_k",       "name": "Housing in Context",                             "ects": 10, "season": "W",  "level": 3, "tags": ["urban"],                         "description": "Housing programs, urban landscape context and housing production."},
    # ── Special Modules (Sondermodule) ──────────────────────────────────────
    {"slug": "s_ai",           "name": "AI in Architectural Design & Material Computation", "ects": 10, "season": "W",  "level": 3, "tags": ["technology"],               "description": "Machine learning for architects, AI design computation, theory and ethics.", "special": True},
    {"slug": "s_energy",       "name": "Building & Urban Energy Systems",                "ects": 10, "season": "S",  "level": 3, "tags": ["sustainability", "technology"], "description": "Building systems and controls, urban energy simulation approaches.", "special": True},
    {"slug": "s_timber",       "name": "Urban Timber Construction",                      "ects": 10, "season": "W",  "level": 3, "tags": ["technology", "sustainability"], "description": "Modern timber construction, sustainable wood hybrids, material flows.", "special": True},
    {"slug": "s_baudenk",      "name": "Heritage Construction Materials",                "ects": 10, "season": "W",  "level": 3, "tags": ["history", "sustainability"],    "description": "Historic materials, structural analysis, material reuse and recycling.", "special": True},
    {"slug": "s_robotics",     "name": "Robotics & AI in Everyday Spaces",               "ects": 10, "season": "W",  "level": 3, "tags": ["technology"],                  "description": "Human-centered product design for embedded systems in architectural spaces.", "special": True},
]


# ── Building Sciences & Environment 066 444 modules ──────────────────────────
BSE_MODULES = [
    # ── Level 1 – Introductory ──────────────────────────────────────────────
    {"slug": "sci_research",    "name": "Science & Research Fundamentals",              "ects": 10, "season": "W",  "level": 1, "tags": ["technology", "sustainability"], "description": "Scientific research methods, mathematical foundations, physics for building science, and scientific writing."},
    {"slug": "bldg_physics",    "name": "Building Physics & Performance Assessment",    "ects": 5,  "season": "WS", "level": 1, "tags": ["technology", "sustainability"], "description": "Fundamentals of building physics: thermal, visual and acoustical aspects of building performance."},
    {"slug": "struct_fund",     "name": "Structural Design, Risk & Reliability",        "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],                    "description": "Building materials, mechanics of structural design, and introduction to reliability theory of constructions."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "data_comp",       "name": "Data-Driven Design Computing",                 "ects": 5,  "season": "S",  "level": 2, "tags": ["technology", "design"],           "description": "Fundamentals of algorithmic design and methods for utilizing data sources in architectural computing."},
    {"slug": "sustainability2", "name": "Sustainability",                               "ects": 5,  "season": "S",  "level": 2, "tags": ["sustainability"],                 "description": "Introduction to sustainability concepts, current challenges and applied methods for sustainable design."},
    {"slug": "data_proc_1",     "name": "Data & Integrated Processes I",                "ects": 5,  "season": "S",  "level": 2, "tags": ["technology", "design"],           "description": "Data-integrated algorithmic design processes and multi-criteria evolutionary optimization I."},
    {"slug": "data_proc_2",     "name": "Data & Integrated Processes II",               "ects": 5,  "season": "W",  "level": 2, "tags": ["technology", "design"],           "description": "Data-integrated algorithmic design processes and multi-criteria evolutionary optimization II."},
    {"slug": "bldg_controls2",  "name": "Building Controls & Diagnostics",              "ects": 10, "season": "W",  "level": 2, "tags": ["technology", "sustainability"],   "description": "Building monitoring, diagnostics, systems and smart controls for building performance."},
    {"slug": "bldg_informatics","name": "Building Informatics",                         "ects": 10, "season": "W",  "level": 2, "tags": ["technology"],                     "description": "Introduction to programming, computational design support methods and current issues in building informatics."},
    {"slug": "tools_media",     "name": "Tools and Media",                              "ects": 5,  "season": "WS", "level": 2, "tags": ["technology", "design"],           "description": "Digital tools and media for building sciences research and design communication."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "applied_research","name": "Applied Research Project",                     "ects": 10, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],   "description": "Hands-on project course and master seminar in building sciences research."},
    {"slug": "bldg_monitoring", "name": "Building Monitoring & Diagnostics",            "ects": 5,  "season": "W",  "level": 3, "tags": ["technology"],                     "description": "Advanced methods in building monitoring, sensor systems and diagnostics."},
    {"slug": "adv_structural",  "name": "Advanced Methods in Structural Design",        "ects": 5,  "season": "W",  "level": 3, "tags": ["technology"],                     "description": "Advanced structural design including complex systems and optimization."},
    {"slug": "ethnographic",    "name": "Ethnographic Methods for Building Science",    "ects": 4,  "season": "W",  "level": 3, "tags": ["sustainability", "urban"],         "description": "Qualitative research, ethnographic observation and user-centred design approaches in building science."},
    {"slug": "diversity_bse",   "name": "Diversity Aspects of Building Sciences",       "ects": 3,  "season": "W",  "level": 3, "tags": ["sustainability", "urban"],         "description": "Diversity and inclusion aspects in building sciences and environmental design."},
    {"slug": "heat_island",     "name": "Heat Island Fever – Summer School",            "ects": 5,  "season": "S",  "level": 3, "tags": ["sustainability", "urban"],         "description": "Intensive summer school exploring urban heat island effects and climate-adaptive design strategies."},
    {"slug": "algo_planning2",  "name": "Algorithms in Planning",                       "ects": 3,  "season": "S",  "level": 3, "tags": ["technology", "urban"],             "description": "Application of algorithmic methods in architectural and urban planning practice."},
    {"slug": "mass_custom2",    "name": "Mass Customization & Individualized Architectural Production", "ects": 2, "season": "S", "level": 3, "tags": ["technology", "design"], "description": "Methods for mass customization and individualized production in architecture."},
    {"slug": "guided_reading",  "name": "Guided Reading Building Science",              "ects": 3,  "season": "WS", "level": 3, "tags": ["technology", "sustainability"],   "description": "Guided reading and critical analysis of current research literature in building science."},
    {"slug": "bldg_ecology2",   "name": "Building Ecology & Human Ecology",             "ects": 5,  "season": "WS", "level": 3, "tags": ["sustainability"],                 "description": "Building ecology principles and human ecology factors in architectural and environmental design."},
    {"slug": "bldg_construct2", "name": "Elements of Building Construction",            "ects": 4,  "season": "WS", "level": 3, "tags": ["technology"],                     "description": "Core elements and methods of building construction systems."},
]


# ── Data Science 066 645 modules ─────────────────────────────────────────────
DS_MODULES = [
    # ── Level 1 – Introductory (Foundations) ────────────────────────────────
    {"slug": "ds_foundations",   "name": "Data Science Foundations",                         "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],              "description": "Statistical computing, experiment design and execution — core foundations of empirical data science."},
    {"slug": "mls_foundations",  "name": "Machine Learning & Statistics Foundations",         "ects": 9,  "season": "W",  "level": 1, "tags": ["technology"],              "description": "Advanced regression and classification methods, and core machine learning algorithms."},
    {"slug": "bdhpc_foundations","name": "Big Data & High Performance Computing Foundations", "ects": 9,  "season": "S",  "level": 1, "tags": ["technology"],              "description": "Advanced database systems and data-intensive computing for large-scale data processing."},
    {"slug": "vast_foundations", "name": "Visual Analytics & Semantic Technologies Foundations","ects": 9,  "season": "WS", "level": 1, "tags": ["technology","design"],   "description": "Information visualization and introduction to semantic systems and knowledge representation."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "domain_aspects",   "name": "Domain-Specific Aspects of Data Science",           "ects": 9,  "season": "WS", "level": 2, "tags": ["technology","management"],"description": "Interdisciplinary lecture series, domain-specific lectures, and a hands-on interdisciplinary project in data science."},
    {"slug": "fds_core",         "name": "Data Acquisition, Stewardship & Survey Methods",    "ects": 6,  "season": "S",  "level": 2, "tags": ["technology"],              "description": "Methods for data acquisition, survey design, and responsible data stewardship practices."},
    {"slug": "mls_core",         "name": "Machine Learning & Statistics – Core",               "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],              "description": "Recommender systems and statistical simulation / computer-intensive methods."},
    {"slug": "bdhpc_core",       "name": "Big Data & HPC – Core",                             "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],              "description": "Basics of parallel computing and writing efficient high-performance programs."},
    {"slug": "vast_core",        "name": "Visual Analytics & Semantic Technologies – Core",   "ects": 6,  "season": "W",  "level": 2, "tags": ["technology","design"],    "description": "Advanced information retrieval and visual data science methods."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "adv_ml_ai",        "name": "Advanced ML & AI (Generative AI, RL, LLMs)",        "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],              "description": "Applied generative AI, LLM-based systems, reinforcement learning and advanced AI programming."},
    {"slug": "deep_learning",    "name": "Deep Learning & Visual Computing",                  "ects": 6,  "season": "WS", "level": 3, "tags": ["technology","design"],    "description": "Deep learning for visual computing, NLP, and machine learning for image and video analysis."},
    {"slug": "bayesian_stats",   "name": "Bayesian Statistics & Regression Modelling",        "ects": 5,  "season": "WS", "level": 3, "tags": ["technology"],              "description": "Bayesian statistics, general regression models and multivariate statistical analysis."},
    {"slug": "hpc_ext",          "name": "High Performance Computing",                        "ects": 6,  "season": "W",  "level": 3, "tags": ["technology"],              "description": "Advanced HPC, GPU architectures and computing, multiprocessor programming and cloud-native systems."},
    {"slug": "algo_methods",     "name": "Algorithmic Methods & Complexity",                  "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],              "description": "Algorithmics, algorithmic geometry, fixed-parameter algorithms, complexity analysis and graph algorithms."},
    {"slug": "nlp_knowledge",    "name": "NLP & Knowledge Systems",                           "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],              "description": "Deep learning for NLP, natural language processing, information extraction and knowledge-based systems."},
    {"slug": "knowledge_graphs", "name": "Knowledge Graphs & Semantic Web",                   "ects": 6,  "season": "S",  "level": 3, "tags": ["technology"],              "description": "Knowledge graphs, semantic web technologies, decidable logics and graph data engineering."},
    {"slug": "security_crypto",  "name": "Security, Cryptography & Privacy",                  "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],              "description": "Advanced cryptography, internet security, systems security, and privacy/explainability in ML."},
    {"slug": "complex_systems",  "name": "Complex Systems & Simulation",                      "ects": 4,  "season": "WS", "level": 3, "tags": ["technology"],              "description": "Complex systems modelling, simulation and self-organizing systems approaches."},
    {"slug": "digital_humanism", "name": "Digital Humanism & Ethics",                         "ects": 3,  "season": "W",  "level": 3, "tags": ["technology","management"], "description": "Digital humanism, ethics of AI and sustainability in computer science."},
    {"slug": "biz_intelligence", "name": "Business Intelligence",                             "ects": 6,  "season": "W",  "level": 3, "tags": ["technology","management"], "description": "Business intelligence methods, data warehousing and decision support systems."},
    {"slug": "sustainability_cs","name": "Sustainability in Computer Science",                 "ects": 3,  "season": "W",  "level": 3, "tags": ["technology","sustainability"],"description": "Sustainability concepts applied to computer science, computational sustainability and green computing."},
    {"slug": "graph_learning",   "name": "Graph Representation Learning & Social Networks",   "ects": 6,  "season": "S",  "level": 3, "tags": ["technology"],              "description": "Graph representation learning, social network analysis and theory of graph data."},
    {"slug": "visualization",    "name": "Visualization & Visual Analytics",                  "ects": 6,  "season": "WS", "level": 3, "tags": ["technology","design"],    "description": "Advanced visualization techniques, visual analytics, medical image processing and knowledge visualization."},
]


# ── Business Informatics 066 926 modules ─────────────────────────────────────
BI_MODULES = [
    # ── Level 1 – Introductory (Foundations) ────────────────────────────────
    {"slug": "bi_da_found",   "name": "Data Analytics Foundation",                      "ects": 6,  "season": "W",  "level": 1, "tags": ["technology","management"],  "description": "Business intelligence fundamentals — data analysis methods for business decision-making."},
    {"slug": "bi_ee_found",   "name": "Enterprise Engineering Foundation",               "ects": 6,  "season": "W",  "level": 1, "tags": ["technology","management"],  "description": "Enterprise and process engineering — modelling, analysing and designing business processes."},
    {"slug": "bi_ise_found",  "name": "Information Systems Engineering Foundation",      "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Model engineering — methods for designing and implementing information systems."},
    {"slug": "bi_ms_found",   "name": "Management Science Foundation",                  "ects": 6,  "season": "W",  "level": 1, "tags": ["management"],               "description": "Human resource management, leadership, and IT-based management principles."},
    {"slug": "bi_em_found",   "name": "Economic Modeling Foundation",                   "ects": 6,  "season": "S",  "level": 1, "tags": ["management","technology"],  "description": "Computational social simulation and econometrics for business informatics."},
    {"slug": "bi_rm_found",   "name": "Research Methods",                               "ects": 3,  "season": "WS", "level": 1, "tags": ["technology","management"],  "description": "Scientific research methods for business informatics — design, execution and reporting."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "bi_da_core",    "name": "Data Analytics – Core",                          "ects": 12, "season": "W",  "level": 2, "tags": ["technology"],               "description": "Experiment design and execution, multivariate statistics and computer-intensive methods."},
    {"slug": "bi_ee_core",    "name": "Enterprise Engineering – Core",                  "ects": 12, "season": "WS", "level": 2, "tags": ["technology","management"],  "description": "E-Commerce, innovation management, and recommender systems with user modeling."},
    {"slug": "bi_em_core",    "name": "Economic Modeling – Core",                       "ects": 12, "season": "WS", "level": 2, "tags": ["management","technology"],  "description": "Computational economics, international trade theory, model-based decision support and simulation."},
    {"slug": "bi_ise_core",   "name": "Information Systems Engineering – Core",         "ects": 12, "season": "WS", "level": 2, "tags": ["technology"],               "description": "Advanced database systems, advanced internet computing and semantic systems."},
    {"slug": "bi_ms_core",    "name": "Management Science – Core",                      "ects": 12, "season": "WS", "level": 2, "tags": ["management"],               "description": "Manufacturing assistance systems, production information management, people & organizations, project financing."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "bi_da_ext",     "name": "Data Analytics Extension – ML & AI",             "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Machine learning, AI programming, deep learning, visualization and advanced analytics methods."},
    {"slug": "bi_ee_ext",     "name": "Enterprise Engineering Extension",               "ects": 6,  "season": "WS", "level": 3, "tags": ["technology","management"],  "description": "IT law, digital humanism, IT governance, knowledge management, software project management, social media."},
    {"slug": "bi_em_ext",     "name": "Economic Modeling Extension",                   "ects": 6,  "season": "WS", "level": 3, "tags": ["management"],               "description": "Dynamic macroeconomics, complex systems, game theory, operations research, environmental economics."},
    {"slug": "bi_ise_ext",    "name": "Information Systems Engineering Extension",      "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Advanced software engineering, IoT, knowledge graphs, distributed systems, cryptography and security."},
    {"slug": "bi_ms_ext",     "name": "Management Science Extension",                  "ects": 6,  "season": "WS", "level": 3, "tags": ["management"],               "description": "Risk management, financial management, strategic management, innovation theory, organization theory."},
    {"slug": "bi_recommender","name": "Recommender Systems & User Modeling",            "ects": 6,  "season": "S",  "level": 3, "tags": ["technology","management"],  "description": "Recommender systems, user modeling, and advanced topics in generative AI for enterprise applications.", "special": True},
    {"slug": "bi_sustainability","name": "Introduction to Computational Sustainability","ects": 6,  "season": "W",  "level": 3, "tags": ["sustainability","technology"],"description": "Computational approaches to sustainability challenges — algorithms, models and data-driven methods."},
]


# ── Logic and Artificial Intelligence 066 931 modules ────────────────────────
LAI_MODULES = [
    # ── Level 1 – Introductory ───────────────────────────────────────────────
    {"slug": "lai_disc_math",    "name": "Discrete Mathematics",                          "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Foundations of discrete mathematics — the mathematical backbone of logic and computer science."},
    {"slug": "lai_logic_comp",   "name": "Logic and Computability",                       "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Formal logic systems, computability theory, and the limits of algorithmic reasoning."},
    {"slug": "lai_algorithmics", "name": "Algorithmics",                                  "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Core algorithmic methods — design, analysis and complexity of fundamental algorithms."},
    {"slug": "lai_logic_ai",     "name": "Logic-based Artificial Intelligence",            "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Foundations of AI through a logic lens: knowledge representation, reasoning and symbolic methods."},
    {"slug": "lai_ml",           "name": "Machine Learning",                              "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Core machine learning theory and methods — supervised, unsupervised and statistical learning."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "lai_adv_logic",    "name": "Advanced Logic: Modal, Nonclassical & Proof Theory","ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],            "description": "Modal logics, nonclassical logics, proof theory and nonstandard deduction systems."},
    {"slug": "lai_knowledge_rep","name": "Knowledge Representation & Reasoning",           "ects": 6,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Principles of knowledge representation, nonmonotonic reasoning and preferences in AI."},
    {"slug": "lai_knowledge_gr", "name": "Knowledge Graphs & Graph Data",                  "ects": 6,  "season": "S",  "level": 2, "tags": ["technology"],               "description": "Knowledge graphs, management of graph data, and theory of graph data structures."},
    {"slug": "lai_algo_complex", "name": "Algorithms & Complexity Theory",                 "ects": 6,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Complexity theory, fixed-parameter algorithms, beyond-exact algorithms and graph-theoretic methods."},
    {"slug": "lai_symbolic_ai",  "name": "Symbolic AI: Argumentation & Social Choice",    "ects": 6,  "season": "S",  "level": 2, "tags": ["technology"],               "description": "Abstract argumentation, algorithmic social choice, problem solving and declarative knowledge processing."},
    {"slug": "lai_ai_society",   "name": "AI Ethics, Society & Human-Centered AI",         "ects": 6,  "season": "WS", "level": 2, "tags": ["technology","management"],  "description": "AI ethics, responsible digital ethics, human-centered AI, digital humanism and computational sustainability."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "lai_deep_ml",      "name": "Advanced Machine Learning & Deep Learning",      "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Generative AI, reinforcement learning, neurosymbolic reasoning, graph representation learning, and theoretical ML foundations."},
    {"slug": "lai_nlp_gen",      "name": "NLP, Generative AI & LLM-based Systems",         "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Deep learning for NLP, applied generative AI, LLM-based systems and algorithms for data science."},
    {"slug": "lai_formal_sec",   "name": "Formal Methods & Security",                      "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Computer-aided verification, formal methods for security/privacy, program analysis and systems engineering.", "special": True},
    {"slug": "lai_crypto",       "name": "Cryptography & Trustworthy Systems",             "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Advanced cryptography, symmetric cryptography, privacy-enhancing technologies and smart contracts.", "special": True},
    {"slug": "lai_quantum",      "name": "Quantum Computing & Probabilistic Reasoning",    "ects": 6,  "season": "S",  "level": 3, "tags": ["technology"],               "description": "Quantum computing foundations and probabilistic reasoning for stochastic AI systems.", "special": True},
    {"slug": "lai_project",      "name": "Project in Logic and Artificial Intelligence",   "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Hands-on research project applying logic and AI methods to real-world problems."},
    {"slug": "lai_seminars",     "name": "Seminars in Logic, AI & Theoretical CS",         "ects": 3,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Research seminars in logic, artificial intelligence, and theoretical computer science."},
    {"slug": "lai_explainable",  "name": "Explainable & Responsible AI",                   "ects": 6,  "season": "WS", "level": 3, "tags": ["technology","management"],  "description": "Explainable AI, critical algorithm studies, virtual/augmented reality and critical theory of media and informatics."},
]


# ── Visual Computing 066 932 modules ─────────────────────────────────────────
VC_MODULES = [
    # ── Level 1 – Introductory ───────────────────────────────────────────────
    {"slug": "vc_comp_graphics",  "name": "Computer Graphics",                            "ects": 6, "season": "W",  "level": 1, "tags": ["technology","design","art"],  "description": "Foundations of computer graphics — rendering pipelines, geometry, shading and real-time graphics."},
    {"slug": "vc_comp_vision",    "name": "Computer Vision",                              "ects": 6, "season": "W",  "level": 1, "tags": ["technology"],                 "description": "Core computer vision — image processing, feature extraction, object detection and recognition."},
    {"slug": "vc_visualization",  "name": "Visualization",                                "ects": 6, "season": "W",  "level": 1, "tags": ["technology","design"],        "description": "Principles of scientific and information visualization — perception, design and interactive display."},
    {"slug": "vc_ml_visual",      "name": "Machine Learning for Visual Computing",         "ects": 6, "season": "W",  "level": 1, "tags": ["technology"],                 "description": "Machine learning methods tailored for visual computing tasks — classification, detection, segmentation."},
    {"slug": "vc_vr_ar",          "name": "Virtual and Augmented Reality",                 "ects": 6, "season": "W",  "level": 1, "tags": ["technology","art"],           "description": "Foundations of VR and AR — display technologies, tracking, interaction and immersive environments."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "vc_adv_graphics",   "name": "Advanced Computer Graphics: Rendering & Geometry","ects": 6, "season": "S", "level": 2, "tags": ["technology","design","art"],"description": "Advanced rendering techniques, geometry processing, introduction to geometry and computer animation and simulation."},
    {"slug": "vc_3d_vision",      "name": "3D Vision & Scene Understanding",               "ects": 6, "season": "S",  "level": 2, "tags": ["technology"],                 "description": "3D vision, scene understanding, surveillance, and computer vision systems programming."},
    {"slug": "vc_info_viz",       "name": "Information Visualization & Visual Analytics",  "ects": 6, "season": "WS", "level": 2, "tags": ["technology","design"],        "description": "Advanced information visualization, visual data science and graph drawing algorithms."},
    {"slug": "vc_deep_learning",  "name": "Deep Learning for Visual Computing",            "ects": 6, "season": "S",  "level": 2, "tags": ["technology"],                 "description": "Deep neural networks for visual computing — CNNs, transformers, generative models for images and video."},
    {"slug": "vc_stat_pattern",   "name": "Statistical Pattern Recognition",               "ects": 6, "season": "W",  "level": 2, "tags": ["technology"],                 "description": "Statistical approaches to pattern recognition — Bayesian methods, classifiers, similarity modeling."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "vc_med_imaging",    "name": "Medical Image Processing & Visualization",      "ects": 6, "season": "S",  "level": 3, "tags": ["technology"],                 "description": "Medical image processing with machine learning, medical visualization and visual analytics.", "special": True},
    {"slug": "vc_vr_labs",        "name": "VR/AR Labs: Mixed Reality & Multimodal Interfaces","ects": 6, "season": "WS","level": 3, "tags": ["technology","art"],         "description": "Mixed reality lab, multimodal interfaces and virtual reality maker lab — hands-on immersive systems."},
    {"slug": "vc_video_analysis", "name": "Video Analysis & Document Analysis",            "ects": 6, "season": "W",  "level": 3, "tags": ["technology"],                 "description": "Video analysis methods, document analysis and computer vision for cultural heritage preservation."},
    {"slug": "vc_gpu_compute",    "name": "GPU Computing & High-Performance Visual Systems","ects": 6, "season": "S",  "level": 3, "tags": ["technology"],                 "description": "GPU architectures and computing, efficient programs and advanced software engineering for visual systems."},
    {"slug": "vc_generative",     "name": "Generative AI & Media and Brain",               "ects": 6, "season": "WS", "level": 3, "tags": ["technology","art"],           "description": "Generative AI for visual computing, media and brain studies — artificial consciousness and creative AI.", "special": True},
    {"slug": "vc_robotics",       "name": "Mobile Robotics & Geometric Methods",           "ects": 6, "season": "S",  "level": 3, "tags": ["technology"],                 "description": "Mobile robotics, heuristic optimization and computer-aided geometric design for applied visual computing."},
    {"slug": "vc_project",        "name": "Project in Visual Computing",                   "ects": 6, "season": "WS", "level": 3, "tags": ["technology","design"],        "description": "Hands-on research project in visual computing — apply graphics, vision or visualization to real problems."},
    {"slug": "vc_seminar",        "name": "Seminar in Visual Computing",                   "ects": 3, "season": "WS", "level": 3, "tags": ["technology","design"],        "description": "Research seminar in visual computing — covering computer vision, graphics and visualization topics."},
]


# ── Media and Human-Centered Computing 066 935 modules ───────────────────────
MHCC_MODULES = [
    # ── Level 1 – Introductory (Foundation) ─────────────────────────────────
    {"slug": "mhcc_artifact",    "name": "Artifact-based Design",                         "ects": 6,  "season": "W",  "level": 1, "tags": ["design","art"],             "description": "Designing interactive artifacts — methods, theory and practice for human-centred design."},
    {"slug": "mhcc_ethics",      "name": "Responsible Digital Ethics",                    "ects": 6,  "season": "W",  "level": 1, "tags": ["technology","sustainability"],"description": "Ethical frameworks for digital technology design — responsibility, fairness and societal impact."},
    {"slug": "mhcc_user_res",    "name": "User Research Methods",                         "ects": 6,  "season": "W",  "level": 1, "tags": ["design","technology"],       "description": "Qualitative and quantitative user research methods for human-centred computing."},
    {"slug": "mhcc_seminar",     "name": "Seminar Media and Human-Centered Computing",    "ects": 3,  "season": "WS", "level": 1, "tags": ["design","art"],             "description": "Research seminar covering current topics in media, HCI and human-centred computing."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "mhcc_design_think","name": "Design Thinking: Ideation & Prototyping",       "ects": 12, "season": "WS", "level": 2, "tags": ["design","art"],             "description": "Full design thinking process — ideation, explorative prototyping and design studies."},
    {"slug": "mhcc_hcai",        "name": "Human-Centered AI & Beyond the Desktop",        "ects": 12, "season": "WS", "level": 2, "tags": ["technology","design"],       "description": "Human-centred AI design and beyond-desktop interaction paradigms — tangible, wearable and embedded systems."},
    {"slug": "mhcc_cv",          "name": "Computer Vision & 3D Vision",                   "ects": 12, "season": "WS", "level": 2, "tags": ["technology"],               "description": "Computer vision and 3D vision for human-centred applications — recognition, tracking and scene analysis."},
    {"slug": "mhcc_critical",    "name": "Critical Theory and Design",                    "ects": 12, "season": "WS", "level": 2, "tags": ["design","art"],             "description": "Critical theory applied to design — cultural, social and political dimensions of interactive systems."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "mhcc_assistive",   "name": "Assistive Technologies & Accessible Internet",  "ects": 12, "season": "WS", "level": 3, "tags": ["technology","sustainability"],"description": "Assistive technologies for people with disabilities, accessible internet and inclusive design.", "special": True},
    {"slug": "mhcc_gameful",     "name": "Gameful Design & Game Production",              "ects": 12, "season": "S",  "level": 3, "tags": ["design","art","technology"], "description": "Gameful design principles, game design theory and hands-on game production."},
    {"slug": "mhcc_vr_ar",       "name": "Virtual, Augmented and Mixed Reality",          "ects": 12, "season": "WS", "level": 3, "tags": ["technology","art"],          "description": "VR/AR, multimodal interfaces, mixed reality lab and virtual reality maker lab."},
    {"slug": "mhcc_music",       "name": "Music Production & Music Interface Design",     "ects": 12, "season": "S",  "level": 3, "tags": ["art","design","technology"],  "description": "Music production techniques and interactive music interface design for creative computing.", "special": True},
    {"slug": "mhcc_human_agent", "name": "Human-Agent Interaction",                       "ects": 12, "season": "S",  "level": 3, "tags": ["technology","design"],       "description": "Interaction with AI agents, robots and autonomous systems from a human-centred perspective."},
    {"slug": "mhcc_wellbeing",   "name": "Wellbeing Technologies & Digital Making",       "ects": 12, "season": "S",  "level": 3, "tags": ["sustainability","design","technology"],"description": "Technology for wellbeing and mental health, digital making and physical computing.", "special": True},
    {"slug": "mhcc_embodied",    "name": "Embodied Systems: Human-Drone Interaction",     "ects": 12, "season": "W",  "level": 3, "tags": ["technology"],               "description": "Embodied interaction with drones and autonomous systems — design, programming and user studies.", "special": True},
    {"slug": "mhcc_viz",         "name": "Visualization & Medical Visual Analytics",      "ects": 12, "season": "WS", "level": 3, "tags": ["design","technology"],       "description": "Information visualization, medical visualization and visual analytics for human-centred applications."},
]


# ── Medical Informatics 066 936 modules ──────────────────────────────────────
MI_MODULES = [
    # ── Level 1 – Introductory ───────────────────────────────────────────────
    {"slug": "mi_med_viz",       "name": "Medical Visualization & Visual Analytics",      "ects": 6,  "season": "S",  "level": 1, "tags": ["technology","design"],       "description": "Medical visualization, visual analytics, and visualization of medical imaging data."},
    {"slug": "mi_img_proc",      "name": "Medical Image Processing & Machine Learning",   "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Medical image processing methods with machine learning for clinical applications."},
    {"slug": "mi_health_data",   "name": "Health Data Science & Information Retrieval",   "ects": 6,  "season": "W",  "level": 1, "tags": ["technology","sustainability"],"description": "Health data science, health information management, retrieval, and data stewardship."},
    {"slug": "mi_clinical_med",  "name": "Clinical Medicine Foundations",                 "ects": 6,  "season": "WS", "level": 1, "tags": ["sustainability"],           "description": "Anatomy, histology, physiology and basics of pathology — foundations for medical informatics.", "special": True},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "mi_biosignal",     "name": "Biosignal & Image Processing",                  "ects": 6,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Biomedical sensors, signals, pattern recognition, computer vision and statistical pattern recognition for medical data."},
    {"slug": "mi_med_bio_info",  "name": "Medical & Bio-Informatics",                     "ects": 6,  "season": "WS", "level": 2, "tags": ["technology","sustainability"],"description": "HCI in healthcare, human augmentation, assistive technologies, pervasive computing in health care, and telemedicine."},
    {"slug": "mi_biomed_sci",    "name": "Biomedical Sciences",                           "ects": 6,  "season": "WS", "level": 2, "tags": ["technology","sustainability"],"description": "Bioinformatics, biostatistics, systems biology, biomechanics and molecular computing.", "special": True},
    {"slug": "mi_healthcare_mgmt","name": "Healthcare Management & Organisation",         "ects": 6,  "season": "WS", "level": 2, "tags": ["management","sustainability"],"description": "Business management, organisation theory, IT law, HR management and IT-based management for healthcare."},
    {"slug": "mi_info_systems",  "name": "Health Information Systems Engineering",        "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Advanced database systems, model engineering, knowledge graphs, semantic systems and information retrieval."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "mi_medical_ai",    "name": "Medical AI & Machine Learning",                 "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Deep learning for NLP, knowledge graphs, machine learning for visual computing and health analytics."},
    {"slug": "mi_health_is",     "name": "Health Data Standards & Hospital IS",           "ects": 3,  "season": "WS", "level": 3, "tags": ["technology","management"],   "description": "Health data standards, IT infrastructures for health care and hospital information systems.", "special": True},
    {"slug": "mi_biomed_eng",    "name": "Biomedical Engineering & Rehabilitation",       "ects": 6,  "season": "WS", "level": 3, "tags": ["technology","sustainability"],"description": "Biomedical microsystems, rehabilitation engineering, tissue biomechanics and biomedical instrumentation.", "special": True},
    {"slug": "mi_public_health", "name": "Public Health & Digital Health",               "ects": 6,  "season": "WS", "level": 3, "tags": ["sustainability","management"], "description": "Public health policy, digital public health, healthcare management and clinical study planning."},
    {"slug": "mi_vr_hci",        "name": "VR/AR & HCI for Medicine",                     "ects": 6,  "season": "W",  "level": 3, "tags": ["technology","design"],       "description": "Virtual and augmented reality, human-agent interaction and visualization for medical applications."},
    {"slug": "mi_project",       "name": "Project in Medical Informatics",                "ects": 12, "season": "WS", "level": 3, "tags": ["technology","sustainability"],"description": "Applied research project in medical informatics + seminar on medical informatics."},
    {"slug": "mi_wellbeing",     "name": "Wellbeing Technologies & Pervasive Health",     "ects": 6,  "season": "WS", "level": 3, "tags": ["sustainability","technology"], "description": "Wellbeing technologies, pervasive computing in health care, media and brain, and system theory.", "special": True},
]


# ── Software Engineering 066 937 modules ─────────────────────────────────────
SE_MODULES = [
    # ── Level 1 – Introductory ───────────────────────────────────────────────
    {"slug": "se_algorithmics",  "name": "Algorithmics",                                  "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Core algorithmic methods — design, analysis and complexity of fundamental algorithms."},
    {"slug": "se_adv_db",        "name": "Advanced Database Systems",                     "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Advanced database systems — query processing, optimisation and large-scale data management."},
    {"slug": "se_adv_se",        "name": "Advanced Software Engineering",                  "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Advanced software engineering principles — design patterns, architecture and quality assurance."},
    {"slug": "se_formal_methods","name": "Formal Methods in Systems Engineering",          "ects": 6,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Formal specification and verification methods for reliable systems engineering."},
    {"slug": "se_ml",            "name": "Machine Learning",                              "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Core machine learning — supervised, unsupervised and statistical learning methods."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "se_data_mgmt",     "name": "Data Management & Intelligent Systems",          "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Knowledge graphs, logic-based AI, database theory, graph data management and declarative knowledge processing."},
    {"slug": "se_dist_comp",     "name": "Distributed & Next Generation Computing",        "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Advanced internet computing, distributed systems, IoT, quantum computing and serverless architectures."},
    {"slug": "se_prog_langs",    "name": "Software Engineering & Programming Languages",   "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Advanced model engineering, programming paradigms, type systems, logic programming and efficient programs."},
    {"slug": "se_verification",  "name": "Verification & Automated Reasoning",             "ects": 6,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Computer-aided verification, automated deduction, automata and logic, program analysis, SAT algorithms."},
    {"slug": "se_se_project",    "name": "Advanced Software Engineering Project",          "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Hands-on advanced software engineering project — applying design, architecture and quality methods."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "se_hpc",           "name": "High Performance Computing",                    "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Advanced HPC, GPU architectures, multiprocessor programming, Green HPC and HPC for AI.", "special": True},
    {"slug": "se_robotics",      "name": "Automation Systems & Mobile Robotics",           "ects": 6,  "season": "S",  "level": 3, "tags": ["technology"],               "description": "Mobile robotics, autonomous racing cars, IoT in automation and programming principles for robotics.", "special": True},
    {"slug": "se_adv_ml",        "name": "Advanced Machine Learning & Generative AI",     "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Generative AI, reinforcement learning, graph representation learning, ML for optimization and deep learning foundations."},
    {"slug": "se_security",      "name": "Security & Privacy",                            "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Advanced cryptography, privacy-enhancing technologies, network security, formal methods for security, smart contracts.", "special": True},
    {"slug": "se_ai_security",   "name": "AI for Computer Security",                      "ects": 6,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Machine learning for computer security, cryptocurrencies, privacy and trust in decentralized systems."},
    {"slug": "se_societal",      "name": "Societal Impact & Responsible Computing",        "ects": 6,  "season": "WS", "level": 3, "tags": ["technology","management"],   "description": "AI ethics, responsible digital ethics, critical algorithm studies, computational sustainability, human-agent interaction.", "special": True},
    {"slug": "se_hcai",          "name": "Human-Centered AI & Learning Technologies",     "ects": 6,  "season": "WS", "level": 3, "tags": ["technology","design"],       "description": "Advanced human-centred AI, learning technologies and analytics, artifact-based design."},
    {"slug": "se_project",       "name": "Project in Computer Science",                   "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Applied research project in computer science — 2-part project covering selected SE specialisation area."},
    {"slug": "se_algo_complex",  "name": "Advanced Algorithms & Complexity",              "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Complexity theory, fixed-parameter algorithms, beyond-exact algorithms, algorithmic geometry and graph theory."},
]


# ── Electrical Power Engineering & Sustainable Energy Systems 066 503 ─────────
EPESES_MODULES = [
    # ── Level 1 – Introductory (Foundations) ────────────────────────────────
    {"slug": "ep_drives_fund",   "name": "Electrical Drives & Power Electronics Foundations","ects": 9, "season": "W",  "level": 1, "tags": ["technology","sustainability"],"description": "Electrical drives, electrical machines and power electronics — the fundamentals of energy conversion systems."},
    {"slug": "ep_energy_conv",   "name": "Energy Conversion & Transmission",                "ects": 9, "season": "W",  "level": 1, "tags": ["technology","sustainability"],"description": "Power plants, renewable power systems and power transmission and distribution fundamentals."},
    {"slug": "ep_energy_econ",   "name": "Energy Economics Foundations",                    "ects": 9, "season": "WS", "level": 1, "tags": ["sustainability","management"], "description": "Energy economics and energy modelling and analysis — foundations of sustainable energy systems planning."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "ep_drives_prac",   "name": "Drives & Power Electronics – Practice",           "ects": 9, "season": "S",  "level": 2, "tags": ["technology"],               "description": "Laboratory exercises on electrical drives and advanced power electronics with EMC."},
    {"slug": "ep_grid_prac",     "name": "Power Grid Operations – Practice",                "ects": 9, "season": "WS", "level": 2, "tags": ["technology","sustainability"],"description": "High voltage technology, operating processes in transmission/distribution networks, and power systems laboratory."},
    {"slug": "ep_smart_grids",   "name": "Smart Grids from Network Perspective",            "ects": 9, "season": "WS", "level": 2, "tags": ["technology","sustainability","urban"],"description": "Smart grids from the power grid perspective and associated seminar on smart grid challenges."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "ep_eff_drives",    "name": "Efficient Drives – Advanced Drive Technology",    "ects": 9, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Advanced drive technology, electrical machines advanced studies and related seminars."},
    {"slug": "ep_energy_econ_adv","name": "Energy Network Economics & Renewables",          "ects": 9, "season": "S",  "level": 3, "tags": ["sustainability","management"], "description": "Energy network economics, renewable energy system economics, climate change and environmental protection in energy."},
    {"slug": "ep_emobility",     "name": "E-Mobility & Electrochemical Energy Storage",     "ects": 9, "season": "WS", "level": 3, "tags": ["sustainability","technology","urban"],"description": "Electric road vehicles, e-mobility, electrochemical energy conversion and storage, and energy economics in transport.", "special": True},
    {"slug": "ep_smart_grids_it","name": "Information Technology in Smart Grids",          "ects": 9, "season": "WS", "level": 3, "tags": ["technology","sustainability","urban"],"description": "IT in smart grids, smart grids project — digital control and communication for intelligent power networks.", "special": True},
    {"slug": "ep_mechatronics",  "name": "Mechatronic Systems",                             "ects": 9, "season": "W",  "level": 3, "tags": ["technology"],               "description": "Mechatronic systems theory and laboratory — integration of mechanical, electrical and control systems."},
    {"slug": "ep_energy_modelling","name": "Energy & Environmental System Modelling",       "ects": 9, "season": "WS", "level": 3, "tags": ["sustainability","technology"], "description": "Open source energy system modelling, environmental system modelling and electricity/water economics.", "special": True},
    {"slug": "ep_optimal_control","name": "Nonlinear Dynamic Systems & Optimal Control",   "ects": 9, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Nonlinear dynamic systems and control, and optimization-based control methods for energy systems."},
    {"slug": "ep_traction",      "name": "Traction Drive Systems",                          "ects": 9, "season": "WS", "level": 3, "tags": ["technology","sustainability"], "description": "Electrical vehicles and railways, traction drives design and electric traction drive systems.", "special": True},
    {"slug": "ep_high_speed",    "name": "High-Speed Electrical Drives & Machine Design",  "ects": 9, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Dynamics of rotating machines, magnetic bearings technology and special electrical machine design."},
]


# ── Information and Communication Engineering 066 507 modules ─────────────────
ICE_MODULES = [
    # ── Level 1 – Introductory (Foundations) ────────────────────────────────
    {"slug": "ice_sig_proc",     "name": "Signal Processing 1 & 2",                       "ects": 9,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Signal processing foundations — discrete-time systems, transforms, filtering and spectral analysis."},
    {"slug": "ice_ml_basics",    "name": "Machine Learning Basics for ICE",                "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Convex optimization for ICE and machine learning algorithms — mathematical foundations of data-driven systems."},
    # ── Level 2 – Core (ICE Deepening) ──────────────────────────────────────
    {"slug": "ice_comm_nets",    "name": "Communication Networks",                         "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Communication Networks 1 & 2 — protocols, architectures and analysis of modern communication systems."},
    {"slug": "ice_wireless",     "name": "Wireless Communications",                        "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Wireless Communications 1 & 2 and laboratory — physical layer design for wireless systems."},
    {"slug": "ice_rf",           "name": "RF Techniques",                                  "ects": 9,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Radio-frequency techniques and lab — antenna systems, RF circuits and measurement techniques."},
    {"slug": "ice_ml_special",   "name": "Special Topics in Machine Learning",             "ects": 9,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Graph information processing and statistical reinforcement learning for ICE applications."},
    {"slug": "ice_photonics",    "name": "Photonic & Optical Communications",              "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Photonics, optical communications and optical systems — light-based communication technologies."},
    {"slug": "ice_adv_ml",       "name": "Advanced Machine Learning",                      "ects": 9,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Probabilistic machine learning and ML laboratory — advanced statistical and deep learning methods."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "ice_adv_wireless", "name": "Advanced Wireless Communications",               "ects": 9,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Advanced wireless communications 1, 2, 3 and mobile digital communications — 5G and beyond."},
    {"slug": "ice_adv_sig_proc", "name": "Advanced Signal Processing",                    "ects": 9,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Parameter estimation, signal detection, source coding and signal processing seminar."},
    {"slug": "ice_adv_photonics","name": "Advanced Photonics",                             "ects": 9,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Advanced photonics topics and seminar — photonic integration and optical system design.", "special": True},
    {"slug": "ice_net_security", "name": "Network Security",                               "ects": 9,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Network security, advanced network security topics and communication networks seminar."},
    {"slug": "ice_robotics",     "name": "Robotics & Control Systems",                     "ects": 9,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Foundations of robotics, control systems, manipulation and locomotion, and robot learning.", "special": True},
    {"slug": "ice_robot_vision", "name": "Robot Vision & Machine Vision",                  "ects": 9,  "season": "W",  "level": 3, "tags": ["technology","design"],       "description": "Robot vision selected topics, robot vision in industry & research, and machine vision methods.", "special": True},
    {"slug": "ice_ai",           "name": "Artificial Intelligence & Deep Learning",        "ects": 9,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Applied deep learning, probabilistic reasoning and generative AI for engineering applications."},
    {"slug": "ice_smart_grids",  "name": "Smart Grids & Energy Economics",                 "ects": 9,  "season": "WS", "level": 3, "tags": ["technology","sustainability","urban"],"description": "IT in smart grids, smart grids from network perspective, energy economics and renewable energy systems."},
    {"slug": "ice_integrated_circuits","name": "Integrated Circuits & Electronics",        "ects": 9,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Analog and digital integrated circuits, advanced circuit design, MEMS and sensor technologies."},
    {"slug": "ice_optimal_control","name": "Nonlinear Dynamic Systems & Optimal Control",  "ects": 9,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Nonlinear dynamic systems and optimization-based control methods for ICE applications."},
    {"slug": "ice_biomedical",   "name": "Biomedical Engineering & Biology",               "ects": 9,  "season": "W",  "level": 3, "tags": ["technology","sustainability"], "description": "Biomedical sensors and signals, biophysics, anatomy, medical image processing and bioinformatics.", "special": True},
]


# ── Microelectronics and Photonics 066 508 modules ────────────────────────────
MEP_MODULES = [
    # ── Level 1 – Introductory (Mandatory Foundations) ───────────────────────
    {"slug": "mep_tech_mat",     "name": "Technology & Materials of Microelectronics/Photonics","ects": 9, "season": "W", "level": 1, "tags": ["technology"],            "description": "Materials, process technologies and technology laboratory for microelectronics, photonics and MEMS."},
    {"slug": "mep_photonics_qe", "name": "Photonics & Quantum Electronics",                "ects": 9, "season": "W",  "level": 1, "tags": ["technology"],               "description": "Photonics 2, optical systems and quantum electronics — light-matter interaction at device level."},
    {"slug": "mep_integrated",   "name": "Integrated Circuits",                             "ects": 9, "season": "W",  "level": 1, "tags": ["technology"],               "description": "Analog and digital integrated circuits with laboratory exercises — IC design and implementation."},
    {"slug": "mep_devices",      "name": "Electronic Devices & Systems",                   "ects": 9, "season": "WS", "level": 1, "tags": ["technology"],               "description": "Integrated devices, MEMS, and device modeling — fundamentals of electronic component design."},
    # ── Level 2 – Core (Advanced Mandatory + Specialization) ────────────────
    {"slug": "mep_tech_adv",     "name": "Advanced Technology & Materials",                 "ects": 9, "season": "S",  "level": 2, "tags": ["technology"],               "description": "Advanced materials, processes and technologies for microelectronics, photonics and MEMS."},
    {"slug": "mep_applied_phot", "name": "Applied Photonics & Optical Communications",     "ects": 9, "season": "WS", "level": 2, "tags": ["technology"],               "description": "Advanced photonics and optical communications — photonic systems, devices and applications."},
    {"slug": "mep_qe_adv",       "name": "Advanced Quantum Electronics",                   "ects": 9, "season": "S",  "level": 2, "tags": ["technology"],               "description": "Solid state electronics, advanced quantum electronics and quantum calculation methods.", "special": True},
    {"slug": "mep_ic_adv",       "name": "Advanced Integrated Circuit Design",             "ects": 9, "season": "W",  "level": 2, "tags": ["technology"],               "description": "Advanced circuit design and mixed-signal IC seminar — high-performance IC architecture."},
    {"slug": "mep_sensors_adv",  "name": "Advanced Sensors, Actuators & MEMS",             "ects": 9, "season": "W",  "level": 2, "tags": ["technology"],               "description": "Modern sensor technologies, actuators and microsystems technology laboratory."},
    # ── Level 3 – Extension (Elective) ──────────────────────────────────────
    {"slug": "mep_emerging",     "name": "Emerging Devices & Power Applications",          "ects": 9, "season": "WS", "level": 3, "tags": ["technology","sustainability"],"description": "Future memory and logic devices, novel nano/optoelectronic components, emerging devices in power applications.", "special": True},
    {"slug": "mep_electrochm",   "name": "Electrochemical Energy Conversion & Storage",    "ects": 9, "season": "WS", "level": 3, "tags": ["technology","sustainability"],"description": "Electrochemical energy conversion and storage, investigation methods and electrochemical materials.", "special": True},
    {"slug": "mep_coherent_opt", "name": "Coherent Optics & Nano-Photonics",              "ects": 9, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Fourier optics, nonlinear optics, optical precision metrology, nano-photonics and advanced quantum electronics.", "special": True},
    {"slug": "mep_laser",        "name": "Novel Optical Sources & Laser Systems",          "ects": 9, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Photonic integrated circuits, solid-state lasers, ultrafast lasers and semiconductor laser modeling.", "special": True},
    {"slug": "mep_mems_nano",    "name": "Micro- & Nanosystem Technology",                 "ects": 9, "season": "W",  "level": 3, "tags": ["technology"],               "description": "MEMS simulation, micro- and nanosensors, nanomechanical systems and MEMS/NEMS theory and modeling."},
    {"slug": "mep_more_moore",   "name": "More-than-Moore ICs and Systems",                "ects": 9, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Optoelectronic integrated circuits, MEMS technology and devices, new trends in IC design."},
    {"slug": "mep_nanoelectron", "name": "Nanoelectronics",                                "ects": 9, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Semiconductor process modeling, nanoelectronics, processing chemistry, nanostructuring and heterostructures.", "special": True},
    {"slug": "mep_reliability",  "name": "Microelectronics Reliability",                   "ects": 9, "season": "W",  "level": 3, "tags": ["technology"],               "description": "Reliability of microelectronic devices, process reliability and microelectronics reliability seminar."},
]


# ── Automation and Robotic Systems 066 515 modules ────────────────────────────
ARS_MODULES = [
    # ── Level 1 – Introductory ───────────────────────────────────────────────
    {"slug": "ars_automation",   "name": "Automation & Industrial Systems",                "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Responsible research practice, industrial automation and industrial communication systems."},
    {"slug": "ars_mechatronics", "name": "Mechatronic Systems",                            "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Mechatronic systems theory and laboratory — integration of mechanical, electrical and control components."},
    {"slug": "ars_robotics_ctrl","name": "Foundations of Robotics & Control Systems",      "ects": 9,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Foundations of robotics, control systems theory and control systems laboratory exercises."},
    {"slug": "ars_ml_auto",      "name": "Machine Learning & Autonomous Systems",          "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Machine learning and machine vision — core AI foundations for autonomous robotic systems."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "ars_hcr",          "name": "Human-Centered Robotics",                        "ects": 9,  "season": "S",  "level": 2, "tags": ["technology","design"],       "description": "Manipulation and locomotion, and robot learning — building robots that work with and for humans."},
    {"slug": "ars_power_drives", "name": "Power Electronics & Drive Technology",           "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Power electronics, advanced power electronics & EMC, and high-dynamic PM-synchronous machine control."},
    {"slug": "ars_modeling_ctrl","name": "Advanced Modeling & Control",                    "ects": 9,  "season": "W",  "level": 2, "tags": ["technology"],               "description": "Advanced methods in mathematical modeling, nonlinear control and control of distributed parameter systems."},
    {"slug": "ars_nonlinear",    "name": "Nonlinear Dynamic Systems & Optimal Control",   "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],               "description": "Nonlinear dynamic systems and control, optimization and optimization-based control methods."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "ars_robot_vision", "name": "Robot Vision",                                   "ects": 9,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Robot vision selected topics and robot vision in industry & research — perception for autonomous systems.", "special": True},
    {"slug": "ars_project",      "name": "Mechatronics & Robotics Project",                "ects": 9,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Hands-on mechatronics and robotics project — applying systems integration in real robotic challenges."},
    {"slug": "ars_precision",    "name": "Precision Engineering",                          "ects": 9,  "season": "S",  "level": 3, "tags": ["technology"],               "description": "Nanometrology and optical metrology — precision measurement and engineering at nanometer scale.", "special": True},
    {"slug": "ars_3d_vision",    "name": "3D Vision & Human-Robot Interaction",            "ects": 6,  "season": "S",  "level": 3, "tags": ["technology","design"],       "description": "3D vision, human-robot interaction and statistical pattern recognition for robotic perception."},
    {"slug": "ars_adv_ml",       "name": "Advanced ML & Deep Learning for Robotics",       "ects": 6,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Applied deep learning, theoretical foundations of ML, and advanced robot learning methods."},
    {"slug": "ars_sig_proc",     "name": "Signal Processing for Automation",               "ects": 9,  "season": "W",  "level": 3, "tags": ["technology"],               "description": "Signal processing 1 & 2 — digital signal analysis and filtering for robotic sensing systems."},
    {"slug": "ars_sensors_net",  "name": "Sensor Networks & Safety-Critical Systems",      "ects": 9,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "Sensor networks laboratory and safety-critical systems in air traffic control — dependable automation.", "special": True},
    {"slug": "ars_bioproc",      "name": "Bioprocess Technology",                          "ects": 9,  "season": "WS", "level": 3, "tags": ["sustainability","technology"],"description": "Biochemical engineering, bioprocess modeling, and biosensors — automation meets life sciences.", "special": True},
    {"slug": "ars_hands_on",     "name": "Hands-On Robots: From Concepts to Real Manipulators","ects": 6, "season": "S",  "level": 3, "tags": ["technology"],            "description": "Practical project course — building and programming real robotic manipulators from concept to deployment."},
]


# ── International Master Programme Cartography 066 200 modules ───────────────
# Note: International joint programme — TU Wien hosts one semester (30 ECTS).
# The remaining 90 ECTS are completed at partner universities (TU München, TU Dresden, etc.)
CART_MODULES = [
    # ── Level 1 – Introductory ───────────────────────────────────────────────
    {"slug": "crt_theory",       "name": "Theoretical Cartography",                        "ects": 3,  "season": "S",  "level": 1, "tags": ["technology","design"],       "description": "Foundations of cartographic theory — map design principles, symbolisation and cartographic communication."},
    {"slug": "crt_interfaces",   "name": "Cartographic Interfaces",                        "ects": 3,  "season": "S",  "level": 1, "tags": ["technology","design"],       "description": "Designing and developing cartographic user interfaces for interactive map applications."},
    {"slug": "crt_info_systems", "name": "Cartographic Information Systems",               "ects": 3,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Cartographic information systems — spatial data management, GIS integration and map database design."},
    # ── Level 2 – Core ──────────────────────────────────────────────────────
    {"slug": "crt_lbs",          "name": "Location Based Services",                        "ects": 5,  "season": "S",  "level": 2, "tags": ["technology","urban"],         "description": "Location-based services — mobile cartography, positioning systems and context-aware geo-applications."},
    {"slug": "crt_programming",  "name": "Programming Cartographic Tasks",                 "ects": 3,  "season": "S",  "level": 2, "tags": ["technology"],               "description": "Programming methods for cartographic applications — scripting, automation and geo-data processing."},
    {"slug": "crt_multimedia",   "name": "Multimedia Cartography & GeoCommunication",      "ects": 3,  "season": "S",  "level": 2, "tags": ["technology","design"],       "description": "Multimedia cartography, geocommunication and interactive atlas design for diverse user groups."},
    # ── Level 3 – Extension ─────────────────────────────────────────────────
    {"slug": "crt_web_mapping",  "name": "Web Mapping",                                    "ects": 3,  "season": "S",  "level": 3, "tags": ["technology","design"],       "description": "Web mapping technologies — tile servers, web APIs, online map portals and interactive web maps."},
    {"slug": "crt_geo_media",    "name": "Geo-Media Techniques",                           "ects": 2,  "season": "S",  "level": 3, "tags": ["technology","design"],       "description": "Geo-media production techniques — cartographic publishing, print and digital map production workflows."},
    {"slug": "crt_project",      "name": "Project Map Creation",                           "ects": 3,  "season": "S",  "level": 3, "tags": ["technology","design"],       "description": "Applied cartographic project — creating professional maps from concept through design to publication."},
    {"slug": "crt_seminar",      "name": "Seminar for Geoinformation and Cartography",     "ects": 3,  "season": "S",  "level": 3, "tags": ["technology","urban"],         "description": "Research seminar covering current topics in geoinformation science and cartography."},
]


# ── Geodesy and Geoinformation 066 421 modules ────────────────────────────────
GEO421_MODULES = [
    # ── Compulsory: In-depth Study of Fundamentals ──────────────────────────
    {"slug": "geo_param_est",    "name": "Parameter Estimation",                              "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Advanced statistical methods for parameter estimation in geodetic and geoinformation problems."},
    {"slug": "geo_intro_sem",    "name": "Introductory Seminar (Geodesy)",                    "ects": 1,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Orientation seminar for the Master programme in Geodesy and Geoinformation."},
    {"slug": "geo_sem_geod",     "name": "Seminar in Geodesy & Engineering Geodesy",          "ects": 2,   "season": "WS", "level": 2, "tags": ["technology"],                   "description": "Research seminar in geodesy and engineering geodesy topics."},
    {"slug": "geo_sem_photo",    "name": "Seminar in Photogrammetry & Remote Sensing",        "ects": 2,   "season": "WS", "level": 2, "tags": ["technology"],                   "description": "Research seminar covering photogrammetry and remote sensing methods."},
    {"slug": "geo_sem_geoinf",   "name": "Seminar in Geoinformation & Cartography",           "ects": 2,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Research seminar in geoinformation systems and cartography."},
    {"slug": "geo_sem_geosci",   "name": "Seminar in Geosciences",                            "ects": 3,   "season": "WS", "level": 2, "tags": ["technology"],                   "description": "Advanced research seminar in a chosen geoscience specialisation."},
    # ── Specialisation: Applied Geoinformation ──────────────────────────────
    {"slug": "geo_gis_impl",     "name": "Implementation of a GIS",                           "ects": 4,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Practical implementation of geographic information systems, including design and application."},
    {"slug": "geo_mobile_gis",   "name": "Mobile GIS",                                        "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Mobile geographic information systems, field data collection and mobile mapping applications."},
    {"slug": "geo_lbs",          "name": "Location-based Services",                           "ects": 4.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Design and implementation of location-based services, positioning and mobile applications."},
    {"slug": "geo_carto_prog",   "name": "Programming Cartographic Tasks",                    "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Programming approaches for cartographic data processing and visualisation."},
    # ── Specialisation: Earth Observation ──────────────────────────────────
    {"slug": "geo_earth_obs",    "name": "Applied Earth Observation",                         "ects": 3,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Application of satellite and aerial earth observation data for environmental and geospatial analysis."},
    {"slug": "geo_eo_retrieval", "name": "Data Retrieval in Earth Observation",               "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Methods for retrieving and processing data from earth observation missions."},
    {"slug": "geo_eo_intro",     "name": "Introduction to Earth Observation",                 "ects": 1.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Fundamentals of earth observation systems, satellite platforms and sensor technologies."},
    # ── Specialisation: Climate & Environmental Remote Sensing ──────────────
    {"slug": "geo_climate_rs",   "name": "Climate and Environmental Remote Sensing",          "ects": 3,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Remote sensing methods applied to climate monitoring, land cover and environmental change."},
    {"slug": "geo_meteorology",  "name": "Intro to Meteorology and Climatology",              "ects": 2,   "season": "S",  "level": 1, "tags": ["sustainability"],               "description": "Fundamentals of meteorology and climatology for geoscientific applications."},
    {"slug": "geo_model_data",   "name": "Model-Data Integration in Earth System Science",    "ects": 3,   "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Integration of computational models and observational data in earth system science."},
    # ── Specialisation: Space Geodesy ───────────────────────────────────────
    {"slug": "geo_atm_space",    "name": "Atmospheric Effects in Space Geodesy",              "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Atmospheric signal delays and corrections in space-based geodetic measurements."},
    {"slug": "geo_space_tech",   "name": "Modern Space Geodetic Techniques",                  "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "GNSS, VLBI, SLR and other modern space geodetic measurement techniques."},
    {"slug": "geo_vlbi",         "name": "Very Long Baseline Interferometry",                 "ects": 3,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "VLBI theory, data processing and applications in space geodesy and astrometry."},
    # ── Specialisation: Advanced Engineering Geodesy ────────────────────────
    {"slug": "geo_eng_geod",     "name": "Advanced Engineering Geodesy",                      "ects": 6,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "High-precision geodetic measurement methods for engineering and industrial applications."},
    {"slug": "geo_meas_ex",      "name": "Measuring Exercise: Engineering Geodetic Metrology","ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Practical field exercise in engineering geodetic measurement and metrology."},
    # ── Specialisation: Cadastre ─────────────────────────────────────────────
    {"slug": "geo_cadastre",     "name": "Cadastre (Advanced)",                               "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced cadastral systems, land register law and property boundary determination."},
    {"slug": "geo_prop_law",     "name": "Real Property Law",                                 "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Legal foundations of real property, land registration and cadastral law in Austria."},
    # ── Specialisation: Microwave Remote Sensing ────────────────────────────
    {"slug": "geo_microwave",    "name": "Microwave Remote Sensing",                          "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "SAR, radar interferometry and microwave sensor applications in remote sensing."},
    # ── Specialisation: Advanced Photogrammetry ─────────────────────────────
    {"slug": "geo_adv_photo",    "name": "Advanced Photogrammetry",                           "ects": 6,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Advanced photogrammetric methods: aerial triangulation, 3D reconstruction and LiDAR."},
    # ── Specialisation: Law & Management ────────────────────────────────────
    {"slug": "geo_plan_law",     "name": "Building and Planning Law",                         "ects": 2,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Austrian building regulations, planning law and their application in geodetic practice."},
    {"slug": "geo_civil_mgmt",   "name": "Management for Civil Engineers",                    "ects": 3,   "season": "W",  "level": 3, "tags": ["management"],                   "description": "Business management principles and office administration for civil engineering practice."},
    # ── Specialisation: Gravity Field & Earth Rotation ──────────────────────
    {"slug": "geo_earth_rot",    "name": "Earth Rotation and Global Dynamic Processes",       "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Earth rotation variations, polar motion and relationship to global geodynamic processes."},
    {"slug": "geo_gravity_mod",  "name": "Global Gravity Field Models",                       "ects": 1.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Global gravity field models from satellite missions (GRACE, GOCE) and their applications."},
    {"slug": "geo_gravity_fld",  "name": "The Gravity Field of the Earth",                    "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Physical geodesy: geoid determination, gravity anomalies and the Earth's gravity field."},
    # ── Specialisation: Statistical Pattern Recognition ──────────────────────
    {"slug": "geo_stat_pattern", "name": "Statistical Pattern Recognition",                  "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Statistical learning methods for pattern classification in geospatial and remote sensing data."},
    # ── Specialisation: Theoretical Cartography ─────────────────────────────
    {"slug": "geo_carto_info",   "name": "Cartographic Information Systems",                  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Design and analysis of cartographic information systems and digital map products."},
    {"slug": "geo_carto_iface",  "name": "Cartographic Interfaces",                           "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "User interface design and interaction concepts for cartographic applications."},
    {"slug": "geo_theo_carto",   "name": "Theoretical Cartography",                           "ects": 3,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Theoretical foundations of cartography: map projections, generalisation and symbolisation."},
    # ── Specialisation: Geoinformation Theory ───────────────────────────────
    {"slug": "geo_adv_gis",      "name": "Advanced GIS",                                      "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced GIS concepts: spatial databases, topology, spatial analysis and modelling."},
    {"slug": "geo_geom_alg",     "name": "Geometrical Algorithms for GIS",                    "ects": 4,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Computational geometry algorithms applied to geographic information systems."},
    # ── Broadening: Geo-Data and Data Processing ────────────────────────────
    {"slug": "geo_data_qual",    "name": "Data Quality",                                      "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Quality assessment, uncertainty modelling and validation in geodetic and geospatial data."},
    {"slug": "geo_point_cloud",  "name": "Point Cloud Processing",                            "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Processing and analysis of 3D point clouds from LiDAR, photogrammetry and structured light."},
    {"slug": "geo_stat_comp",    "name": "Statistical Computing",                             "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Statistical computing methods and software for geodetic data analysis."},
    # ── Broadening: Navigation and Space ────────────────────────────────────
    {"slug": "geo_astronomy",    "name": "Astronomy – an Overview",                           "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Astronomical fundamentals relevant to geodesy: celestial mechanics, reference frames and time."},
    {"slug": "geo_navigation",   "name": "Navigation",                                        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Principles of navigation systems: inertial navigation, GNSS and integrated positioning."},
    {"slug": "geo_sat_nav",      "name": "Satellite Navigation Systems and Services",         "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Global satellite navigation systems (GPS, Galileo, GLONASS, BeiDou) and their applications."},
    # ── Broadening: Environmental Geophysics ────────────────────────────────
    {"slug": "geo_biogeo",       "name": "Biogeophysics and Environmental Geophysics",        "ects": 1.5, "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Geophysical methods applied to biological and environmental systems."},
    {"slug": "geo_EM_methods",   "name": "Exploration with Electric & EM Methods",            "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Electrical and electromagnetic geophysical exploration techniques for subsurface investigation."},
    {"slug": "geo_seismic",      "name": "Seismic Methods in Near-Surface Geophysics",        "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Seismic refraction, reflection and surface wave methods for near-surface geophysical investigations."},
]


# ── Materials Sciences 066 434 modules ────────────────────────────────────────
MAT434_MODULES = [
    # ── Compulsory: Fundamentals & Theory ───────────────────────────────────
    {"slug": "mat_quantum",      "name": "Applied Quantum Mechanics",                    "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Quantum mechanical foundations for understanding electronic, optical and magnetic properties of materials."},
    {"slug": "mat_science",      "name": "Material Science",                             "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Broad overview of materials science: structure, properties, processing and performance of engineering materials."},
    {"slug": "mat_org_chem",     "name": "Organic Chemistry and Polymer Chemistry",     "ects": 1.5, "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Fundamentals of organic chemistry and polymer chemistry relevant to materials science."},
    {"slug": "mat_phys_chem",    "name": "Physical and Analytical Chemistry",           "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Physical and analytical chemistry methods for characterisation and analysis of materials."},
    {"slug": "mat_solid_chem",   "name": "Solid State Chemistry",                       "ects": 1.5, "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Crystal chemistry, defects and thermodynamics of solid-state materials."},
    # ── Elective Fundamentals & Theory ──────────────────────────────────────
    {"slug": "mat_solid_phys1",  "name": "Solid State Physics I",                       "ects": 3,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Electronic band structure, phonons, optical and transport properties of crystalline solids."},
    {"slug": "mat_solid_phys_pr","name": "Practical Course: Solid State Physics",       "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Hands-on laboratory experiments in solid state physics phenomena and measurement techniques."},
    {"slug": "mat_inorg_synth",  "name": "Synthesis of Inorganic Materials",            "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Synthesis routes for inorganic materials: ceramics, oxides, intermetallics and thin films."},
    {"slug": "mat_nonmetal",     "name": "Material Science of Non-Metallic Materials",  "ects": 2,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Structure and properties of non-metallic materials: ceramics, glasses, polymers and composites."},
    {"slug": "mat_solid_elec",   "name": "Solid State Electronics",                     "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Electronic devices and their materials basis: semiconductors, dielectrics and magnetic materials."},
    {"slug": "mat_elec_mat",     "name": "Materials for Electrical Engineering",        "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Electrical, magnetic and dielectric materials and their applications in electrical engineering."},
    # ── Compulsory: Materials Characterisation ───────────────────────────────
    {"slug": "mat_char_ndt",     "name": "Materials Characterisation and NDT",          "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Methods of materials characterisation and non-destructive testing: microscopy, spectroscopy and diffraction."},
    # ── Elective: Materials Characterisation ────────────────────────────────
    {"slug": "mat_surf_anal",    "name": "Surface Physics and Analytics",               "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Surface physics, electron spectroscopy and analytical methods for surface characterisation."},
    {"slug": "mat_damage",       "name": "Damage Analysis",                             "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Analysis of material failures and damage mechanisms in structural and functional materials."},
    {"slug": "mat_fracture",     "name": "Fracture Mechanics in Civil Engineering",     "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Fracture mechanics concepts and their application to civil engineering materials and structures."},
    {"slug": "mat_crystal",      "name": "Crystallography & Structure Analysis",        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Crystallographic methods and X-ray/neutron diffraction for crystal structure determination."},
    {"slug": "mat_electron_mic", "name": "Electron Microscopy: Principles & Fundamentals","ects": 3, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Transmission and scanning electron microscopy: principles, contrast mechanisms and analytical capabilities."},
    {"slug": "mat_elec_mic_pr",  "name": "Electron Microscopy (Practical)",             "ects": 5,   "season": "WS", "level": 2, "tags": ["technology"],                   "description": "Practical laboratory course in transmission and scanning electron microscopy techniques."},
    # ── Compulsory: Modelling & Simulation ──────────────────────────────────
    {"slug": "mat_multiscale",   "name": "Multiscale Material Modelling",               "ects": 3,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Multiscale modelling approaches linking atomistic, mesoscale and continuum descriptions of materials."},
    {"slug": "mat_fem",          "name": "Introduction to FEM in Solid Mechanics",      "ects": 3,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Finite element method fundamentals applied to structural and mechanical analysis of materials."},
    # ── Elective: Modelling & Simulation ────────────────────────────────────
    {"slug": "mat_comp_mtech",   "name": "Computer Use in Materials Technology",        "ects": 2,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Computational tools and software for materials technology applications."},
    {"slug": "mat_frp",          "name": "Lightweight Design with Fiber-Reinforced Polymers","ects": 4,"season": "W", "level": 2, "tags": ["technology"],                   "description": "Design and analysis of lightweight structures using fibre-reinforced polymer composites."},
    # ── Compulsory: Structural & Functional Materials ────────────────────────
    {"slug": "mat_comp_model",   "name": "Computational Material Modelling",            "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Computational approaches including DFT, molecular dynamics and Monte Carlo for materials modelling."},
    {"slug": "mat_semicond",     "name": "Semiconductor Physics for Materials Engineering","ects": 3, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Band theory, carrier transport and optical properties of semiconductors for materials applications."},
    # ── Elective: Structural & Functional Materials ──────────────────────────
    {"slug": "mat_functional",   "name": "Functional Materials",                        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Smart and functional materials: piezoelectric, magnetostrictive, shape memory and thermoelectric materials."},
    {"slug": "mat_ceramics",     "name": "High Performance Ceramics",                   "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced structural ceramics: synthesis, microstructure, mechanical properties and applications."},
    {"slug": "mat_glass",        "name": "Glass and Glass Materials",                   "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Glass science: composition, structure, properties and technological applications of glasses."},
    {"slug": "mat_biocompat",    "name": "Biocompatible Materials",                     "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Biomaterials: biocompatibility, surface modification and applications in medical devices and implants."},
    {"slug": "mat_microelec_mat","name": "Materials of Microelectronics & Photonics",   "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Materials systems used in microelectronics, photonics and microsystems technology."},
    {"slug": "mat_composites",   "name": "Composites and Hybrid Materials",             "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Composite and hybrid material systems: reinforcement mechanisms, interfaces and mechanical behaviour."},
    {"slug": "mat_photonics",    "name": "Photonics Materials, Processes & Technologies","ects": 3,  "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Materials and processes for photonic devices: optical waveguides, LEDs, lasers and detectors."},
    # ── Compulsory: Materials Technology ────────────────────────────────────
    {"slug": "mat_metallic",     "name": "Materials Science of Metallic Materials",     "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Microstructure, phase transformations, mechanical properties and processing of metallic materials."},
    # ── Elective: Materials Technology ──────────────────────────────────────
    {"slug": "mat_polymers",     "name": "Polymer Materials",                           "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Polymer materials: synthesis, structure-property relationships, processing and applications."},
    {"slug": "mat_waste",        "name": "Waste Management and Disposal Technology",    "ects": 2,   "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Waste management strategies, recycling processes and disposal technologies for materials."},
    {"slug": "mat_steels",       "name": "Materials Science of Steels",                 "ects": 2,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Steel metallurgy: alloying, heat treatment, microstructure control and mechanical properties."},
    {"slug": "mat_micromech",    "name": "Advanced Macro- & Micromechanics of Materials","ects": 4,  "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Advanced continuum and micromechanical models for deformation and failure of materials."},
    {"slug": "mat_nanostructure","name": "Nanostructuring of Low-Dimensional Systems",  "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Fabrication and properties of nanostructured and low-dimensional material systems."},
    {"slug": "mat_machining",    "name": "Machining and Forming",                       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Manufacturing processes: metal cutting, forming operations and their effects on material properties."},
    {"slug": "mat_hydrogen",     "name": "Materials for Hydrogen Technologies",         "ects": 2,   "season": "S",  "level": 3, "tags": ["technology", "sustainability"], "description": "Materials for hydrogen storage, transport and fuel cell applications in clean energy systems."},
]


# ── Biomedical Engineering 066 453 modules ────────────────────────────────────
BME453_MODULES = [
    # ── Life Sciences ────────────────────────────────────────────────────────
    {"slug": "bme_biology",      "name": "Biology",                                      "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Fundamental biology: cell structure, molecular biology, genetics and physiology for engineers."},
    {"slug": "bme_microscopy",   "name": "Introduction to Microscopy in Biology",        "ects": 1.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Optical and fluorescence microscopy techniques applied to biological specimens."},
    {"slug": "bme_biostat",      "name": "Introduction to Biostatistics",                "ects": 1.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Statistical methods for analysis of biological and medical data."},
    {"slug": "bme_anatomy",      "name": "Anatomy and Histology",                        "ects": 4.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Human anatomy, histological organisation of tissues and organs relevant to biomedical engineering."},
    {"slug": "bme_physiology",   "name": "Physiology and Basics of Pathology",           "ects": 4.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Human physiology and pathological processes as a foundation for biomedical device design."},
    # ── Fundamentals Biomedical Engineering ─────────────────────────────────
    {"slug": "bme_biophysics",   "name": "Introduction to Biophysics",                   "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Physical principles underlying biological processes: mechanics, thermodynamics and electrophysiology."},
    {"slug": "bme_biomech",      "name": "Introduction to Biomechanics",                 "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Mechanical analysis of biological structures, movement and forces in the human body."},
    {"slug": "bme_sensors",      "name": "Biomedical Sensors and Signals",               "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Principles of biomedical sensors, signal acquisition and characterisation of physiological signals."},
    {"slug": "bme_instruments",  "name": "Biomedical Instrumentation",                   "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Design and application of biomedical measurement instruments and electronic systems."},
    {"slug": "bme_biochem",      "name": "Introduction to Biological Chemistry",         "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Biochemical foundations: proteins, nucleic acids, enzymes and metabolic pathways."},
    {"slug": "bme_anal_biochem", "name": "Instrumental Analytical Biochemistry",         "ects": 3,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Analytical instruments for biochemical analysis: chromatography, electrophoresis and spectroscopy."},
    {"slug": "bme_adv_biostat",  "name": "Advanced Biostatistics",                       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced statistical analysis methods for clinical and biomedical research data."},
    {"slug": "bme_img_proc",     "name": "Medical Image Processing",                     "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Algorithms for processing and analysing medical images from CT, MRI and other modalities."},
    {"slug": "bme_biocompat",    "name": "Biocompatible Materials",                      "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Biocompatibility requirements, surface modification and regulatory aspects of medical implants."},
    {"slug": "bme_tissue_eng",   "name": "Introduction to Biomaterials & Tissue Engineering","ects": 3,"season": "W", "level": 1, "tags": ["technology"],                   "description": "Biomaterial scaffolds, cell seeding strategies and regenerative medicine applications."},
    {"slug": "bme_cell_bio",     "name": "Molecular Biology of the Cell",                "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Cell biology at the molecular level: signal transduction, gene expression and cell division."},
    {"slug": "bme_sci_comp",     "name": "Modelling and Simulation",                     "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Mathematical modelling and computational simulation methods for biomedical systems."},
    {"slug": "bme_matlab",       "name": "Programming with MATLAB for BME",              "ects": 3,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "MATLAB programming for biomedical data analysis, signal processing and simulation."},
    # ── Biomaterials & Biomechanics ──────────────────────────────────────────
    {"slug": "bme_biomaterials", "name": "Biomaterials",                                 "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Structure-property relationships of metallic, ceramic, polymeric and composite biomaterials."},
    {"slug": "bme_transport",    "name": "Transport Phenomena in Biological Systems",    "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Mass, momentum and heat transfer in biological tissues and physiological systems."},
    {"slug": "bme_comp_biom",    "name": "Computational Biomaterials and Biomechanics",  "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Computational methods for simulating mechanical behaviour of biomaterials and biological tissues."},
    {"slug": "bme_locomotor",    "name": "Modelling of the Human Locomotor System",      "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Musculoskeletal modelling: kinematics, kinetics and muscle force estimation during movement."},
    {"slug": "bme_tissue_biom",  "name": "Tissue Biomechanics",                          "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Mechanical behaviour of biological tissues: bone, cartilage, tendons and soft tissues."},
    {"slug": "bme_multiscale",   "name": "Multiscale Material Modelling",                "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Multiscale modelling from atomistic to continuum scale for biological and engineering materials."},
    {"slug": "bme_fem_biom",     "name": "Finite Element Methods in Biomechanics",       "ects": 5,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "FEM applied to biomechanical problems: implant analysis, bone remodelling and soft tissue simulation."},
    {"slug": "bme_injury",       "name": "Injury Mechanics",                             "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Biomechanics of trauma, injury thresholds and protective equipment design."},
    {"slug": "bme_prosthetics",  "name": "Prosthetics",                                  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Design and biomechanical evaluation of prosthetic limbs and orthopaedic devices."},
    {"slug": "bme_cardiovasc",   "name": "Cardiovascular Fluid Mechanics",               "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Haemodynamics, blood rheology and computational modelling of cardiovascular flows."},
    {"slug": "bme_add_manuf",    "name": "Additive Manufacturing Technologies",           "ects": 2,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "3D printing and additive manufacturing for patient-specific implants and tissue scaffolds."},
    # ── Biomedical Signals & Instrumentation ─────────────────────────────────
    {"slug": "bme_mass_spec",    "name": "Biomedical Mass Spectrometry",                 "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Mass spectrometry techniques and applications in proteomics, metabolomics and clinical diagnostics."},
    {"slug": "bme_biochip",      "name": "Biochip Technologies in Bioanalytical Chemistry","ects": 3, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Microfluidic biochips, lab-on-a-chip systems and biosensor arrays for medical diagnostics."},
    {"slug": "bme_microsys",     "name": "Sensors and Microsystem Technology",           "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "MEMS-based sensors, microsystem design and fabrication for biomedical applications."},
    {"slug": "bme_laser",        "name": "Laser in Physics, Chemistry, Biology & Medicine","ects": 3, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Laser-tissue interactions, photodynamic therapy and laser-based diagnostic techniques."},
    {"slug": "bme_bio_microsys",  "name": "Biomedical Microsystems",                     "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Design and fabrication of microsystems for drug delivery, neural recording and diagnostics."},
    {"slug": "bme_fes",          "name": "Functional Electrostimulation",                "ects": 4.5, "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Theory and clinical practice of functional electrical stimulation for motor rehabilitation."},
    {"slug": "bme_assistive",    "name": "Assistive Technologies",                       "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Assistive devices for people with disabilities: wheelchairs, AAC, prosthetics and neuroprosthetics."},
    {"slug": "bme_lab_chip",     "name": "Lab-on-a-Chip Technologies",                   "ects": 2,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Miniaturised analytical systems integrating sample preparation, reaction and detection on a chip."},
    {"slug": "bme_genomics",     "name": "Genomics Technologies, Processes & Instrumentation","ects": 3,"season": "W","level": 3, "tags": ["technology"],                   "description": "Next-generation sequencing platforms, genomics data pipelines and clinical applications."},
    # ── Mathematical & Computational Biology ────────────────────────────────
    {"slug": "bme_bioinform",    "name": "Bioinformatics for Biomedical Engineers",      "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Sequence analysis, structural bioinformatics and biological databases for biomedical applications."},
    {"slug": "bme_neural_sim",   "name": "Computational Methods in Neural Engineering",  "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Computational modelling of neurons, neural circuits and brain-computer interfaces."},
    {"slug": "bme_ctrl_physiol", "name": "Control Models in Physiology",                 "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Feedback and control theory applied to physiological regulatory systems."},
    {"slug": "bme_neuron_model", "name": "Neuron Modeling",                              "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Biophysical models of neuronal excitability, synaptic transmission and network dynamics."},
    {"slug": "bme_adv_sim",      "name": "Advanced Modeling and Simulation",             "ects": 3,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Advanced computational methods for modelling complex biomedical and physiological systems."},
    {"slug": "bme_cardio_model", "name": "Modelling and Analysis of the Cardiovascular System","ects": 3,"season": "S","level": 3,"tags": ["technology"],                   "description": "Mathematical and computational models of cardiac function, blood flow and vascular mechanics."},
    {"slug": "bme_ml_imaging",   "name": "Machine Learning for Visual Computing",        "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Deep learning architectures for medical image segmentation, classification and reconstruction."},
    {"slug": "bme_data_med",     "name": "Data Generation & Analytics in Medicine",      "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Methods for generating and analysing high-dimensional medical and life science datasets."},
    # ── Medical Physics & Imaging ────────────────────────────────────────────
    {"slug": "bme_comp_img",     "name": "Computer-Assisted Imaging Concepts",           "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Reconstruction algorithms and image formation principles for CT, MRI and nuclear imaging."},
    {"slug": "bme_biom_micro",   "name": "Microscopy of Biomolecules",                   "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced microscopy for visualising biomolecules: super-resolution, FRET and single-molecule methods."},
    {"slug": "bme_med_phys",     "name": "Medical Physics of Diagnostic Imaging",        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Physical principles of X-ray, CT, MRI and ultrasound imaging in clinical diagnostics."},
    {"slug": "bme_func_img",     "name": "Functional Imaging Technology & Devices",      "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "PET, SPECT and fMRI: physical principles, instrumentation and clinical applications."},
    {"slug": "bme_mol_biophys",  "name": "Molecular Biophysics",                         "ects": 3,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Biophysical techniques for studying biomolecular structure and dynamics at single-molecule level."},
    {"slug": "bme_radiation",    "name": "Radiation Physics",                            "ects": 4.5, "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Ionising radiation interactions, dosimetry and radiation protection in medical applications."},
    {"slug": "bme_med_vis",      "name": "Visualization of Medical Data",                "ects": 3,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "3D volume rendering, surface extraction and interactive visualisation of medical imaging data."},
]


# ── Digital Civil Engineering Science 066 522 modules ────────────────────────
DCE522_MODULES = [
    # ── Civil Engineering Foundations ───────────────────────────────────────
    {"slug": "dce_bldg_proc",    "name": "Building Processes and Economics",             "ects": 4,   "season": "W",  "level": 1, "tags": ["technology", "management"],     "description": "Construction project workflows, cost estimation and economic fundamentals for civil engineering."},
    {"slug": "dce_bldg_tech",    "name": "Building Technology",                          "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Structural systems, building materials and construction methods in civil engineering."},
    {"slug": "dce_geotechnics",  "name": "Geotechnics",                                  "ects": 4,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Soil mechanics, foundation engineering, field and laboratory testing methods."},
    {"slug": "dce_infra",        "name": "Infrastructure Fundamentals",                  "ects": 4,   "season": "W",  "level": 1, "tags": ["technology", "urban"],           "description": "Road, rail and tunnel infrastructure: planning, design and construction principles."},
    {"slug": "dce_mechanics",    "name": "Mechanics and Structural Analysis",            "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Statics, structural mechanics and analysis of civil engineering structures."},
    # ── Computer Science Foundations ────────────────────────────────────────
    {"slug": "dce_info_sys",     "name": "Information Systems",                          "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Databases, data models and information system architectures for engineering applications."},
    {"slug": "dce_programming",  "name": "Programming and Algorithms",                   "ects": 8,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Programming fundamentals, algorithms and data structures for engineering problem-solving."},
    {"slug": "dce_security",     "name": "Security and Privacy",                         "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Cybersecurity principles, data privacy regulations and secure system design."},
    {"slug": "dce_vis_comp",     "name": "Visual Computing",                             "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Computer graphics, image processing and 3D geometry for engineering visualisation."},
    # ── Digital Civil Engineering Core ──────────────────────────────────────
    {"slug": "dce_data_sci",     "name": "Data Science Lab",                             "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Practical data science: data wrangling, machine learning pipelines and evaluation for engineering data."},
    {"slug": "dce_bim_struct",   "name": "BIM Data Structure",                           "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "IFC schema, open BIM standards and data modelling for building information models."},
    {"slug": "dce_bim_lifecycle","name": "BIM for Life Cycle",                           "ects": 3,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "BIM applications across the full building life cycle: design, construction, operation and demolition."},
    {"slug": "dce_vr_ar",        "name": "Virtual and Augmented Reality",                "ects": 6,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "VR and AR technologies applied to civil engineering: site visualisation, design review and training."},
    {"slug": "dce_monitoring",   "name": "Monitoring and Sensors",                       "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Structural health monitoring, sensor networks and data acquisition for civil infrastructure."},
    {"slug": "dce_project",      "name": "Project Digital Civil Engineering",            "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Integrated project applying digital tools to a real civil engineering design or analysis problem."},
    {"slug": "dce_robotics",     "name": "Robotics",                                     "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Robotics systems for construction automation, inspection and site logistics."},
    # ── Digital Engineering (Advanced) ──────────────────────────────────────
    {"slug": "dce_bim_lab",      "name": "Integrated BIM Design Lab",                    "ects": 8,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Hands-on lab integrating BIM workflows with structural, MEP and site planning across disciplines."},
    {"slug": "dce_digital_twins","name": "Introduction to Digital Twins for Buildings",  "ects": 2,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Digital twin concepts for buildings and cities: real-time data integration and lifecycle management."},
    {"slug": "dce_risk_climate", "name": "Risk and Climate Impact",                      "ects": 3,   "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Climate risk assessment, resilience planning and impact modelling for civil infrastructure."},
    {"slug": "dce_transport_sys","name": "Applied System Dynamics in Transport",         "ects": 3,   "season": "W",  "level": 2, "tags": ["technology", "urban"],           "description": "System dynamics modelling for transport planning, traffic simulation and policy analysis."},
    {"slug": "dce_settlement",   "name": "Methods and Models in Settlement & Transport Planning","ects": 3,"season": "W","level": 2,"tags": ["technology", "urban"],          "description": "Land use and transport interaction models for urban and regional planning."},
    {"slug": "dce_pavement",     "name": "Pavement Design and Modelling",                "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Structural design of road pavements, material characterisation and performance modelling."},
    {"slug": "dce_num_methods",  "name": "Advanced Numerical Methods",                   "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Finite element and numerical methods for structural and geotechnical engineering analysis."},
    {"slug": "dce_rdm",          "name": "Introduction to Research Data Management",     "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "FAIR data principles, data management plans and open science practices for engineering research."},
    # ── IT in Engineering (Advanced) ────────────────────────────────────────
    {"slug": "dce_ai",           "name": "Artificial Intelligence",                      "ects": 2,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "AI methods including search, knowledge representation and reasoning applied to engineering."},
    {"slug": "dce_ml_deep",      "name": "Applied Machine and Deep Learning",            "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Deep learning architectures for regression, classification and time-series problems in engineering."},
    {"slug": "dce_digital_twin2","name": "Digital Twins",                                "ects": 3,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Advanced digital twin frameworks: sensor fusion, simulation coupling and real-time updating."},
    {"slug": "dce_adv_sw_eng",   "name": "Advanced Software Engineering",                "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Software architecture, design patterns and agile development for large engineering software systems."},
    {"slug": "dce_biz_intel",    "name": "Business Intelligence",                        "ects": 6,   "season": "W",  "level": 2, "tags": ["technology", "management"],     "description": "BI tools, data warehousing and analytics dashboards for engineering and construction management."},
    {"slug": "dce_comp_vision",  "name": "Computer Vision",                              "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Image-based 3D reconstruction, object detection and visual inspection for civil engineering."},
    {"slug": "dce_deep_visual",  "name": "Deep Learning for Visual Computing",           "ects": 6,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Deep neural networks for image segmentation, point cloud processing and visual data analysis."},
    {"slug": "dce_machine_learn","name": "Machine Learning",                             "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Supervised and unsupervised machine learning methods with applications in civil engineering."},
    {"slug": "dce_ml_visual",    "name": "Machine Learning for Visual Computing",        "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "ML methods applied to visual engineering data: image classification, detection and segmentation."},
    {"slug": "dce_semantic",     "name": "Introduction to Semantic Systems",             "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Knowledge graphs, ontologies and linked data for managing engineering and building information."},
    {"slug": "dce_model_eng",    "name": "Model Engineering",                            "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Model-driven engineering: meta-models, domain-specific languages and model transformation."},
    {"slug": "dce_recommender",  "name": "Recommender Systems",                          "ects": 3,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Collaborative filtering, content-based and hybrid recommender system algorithms."},
    {"slug": "dce_info_vis",     "name": "Information Visualization",                    "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Visual representation of complex engineering data: dashboards, spatial views and interactive charts."},
    {"slug": "dce_visual_ds",    "name": "Visual Data Science",                          "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Integrating data science and visualisation for exploratory analysis of engineering datasets."},
    {"slug": "dce_design_think", "name": "Design Thinking: Ideation",                    "ects": 6,   "season": "W",  "level": 2, "tags": ["technology", "management"],     "description": "Design thinking methodology for generating and evaluating innovative engineering solutions."},
    {"slug": "dce_iot",          "name": "Foundations of Ubiquitous Computing and IoT",  "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "IoT architectures, embedded systems and sensor networks for smart infrastructure."},
]


# ── Embedded Computing Systems 066 525 modules ───────────────────────────────
ECS525_MODULES = [
    # ── Basics ───────────────────────────────────────────────────────────────
    {"slug": "ecs_disc_math",    "name": "Discrete Mathematics",                         "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Discrete structures, logic, graph theory and combinatorics for computer science and engineering."},
    {"slug": "ecs_comp_arch",    "name": "Advanced Computer Architecture",               "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Processor microarchitecture, memory hierarchies, parallelism and hardware performance optimisation."},
    {"slug": "ecs_research_prac","name": "Responsible Research Practice",                "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Scientific integrity, research ethics and good practice for computer science and engineering."},
    # ── Electrical Engineering Foundation (Adaptation) ───────────────────────
    {"slug": "ecs_elec_devices", "name": "Electronic Devices",                           "ects": 4,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Semiconductor devices: diodes, transistors, MOSFETs and their use in analogue and digital circuits."},
    {"slug": "ecs_sensors",      "name": "Sensor Systems",                               "ects": 3,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Physical sensing principles, sensor interfaces and signal conditioning for embedded systems."},
    {"slug": "ecs_circuit",      "name": "Circuit Design",                               "ects": 4,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Analogue and digital circuit design, amplifiers, filters and signal processing circuits."},
    {"slug": "ecs_telecomm",     "name": "Telecommunications",                           "ects": 4,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Communication system fundamentals: modulation, channel coding and wireless transmission."},
    # ── CS Foundation (Adaptation) ───────────────────────────────────────────
    {"slug": "ecs_hw_modeling",  "name": "Hardware Modeling",                            "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Hardware description languages (VHDL/Verilog) for modelling and simulating digital systems."},
    {"slug": "ecs_os",           "name": "Operating Systems",                            "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "OS kernels, scheduling, memory management, file systems and real-time operating system concepts."},
    {"slug": "ecs_realtime",     "name": "Real-Time Systems",                            "ects": 2,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Hard and soft real-time scheduling, timing analysis and RTOS design for embedded applications."},
    {"slug": "ecs_automation",   "name": "Industrial Automation",                        "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "PLC programming, industrial control systems and automation architectures."},
    {"slug": "ecs_theory_cs",    "name": "Theoretical Computer Science",                 "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Automata, formal languages, computability and computational complexity theory."},
    {"slug": "ecs_ml",           "name": "Machine Learning",                             "ects": 4.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Supervised and unsupervised machine learning: regression, classification, clustering and evaluation."},
    {"slug": "ecs_mobile_robot", "name": "Introduction to Mobile Robotics",              "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Mobile robot platforms, localisation, mapping and navigation fundamentals."},
    # ── Circuit Design Core Area ─────────────────────────────────────────────
    {"slug": "ecs_hw_sw_co",     "name": "HW/SW Co-Design",                              "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Partitioning hardware and software in embedded systems: co-simulation, synthesis and optimisation."},
    {"slug": "ecs_analog_ic",    "name": "Analog Integrated Circuits",                   "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Design of analogue IC blocks: op-amps, ADCs, DACs and mixed-signal interfaces."},
    {"slug": "ecs_dig_design",   "name": "Advanced Digital Design",                      "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced synchronous and asynchronous digital design, timing closure and FPGA implementation."},
    {"slug": "ecs_soc",          "name": "SoC Architecture and Design",                  "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "System-on-chip architectures, bus interconnects, IP integration and platform-based design."},
    {"slug": "ecs_fpga",         "name": "Advanced FPGA Design",                         "ects": 4.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "High-performance FPGA design: advanced synthesis, partial reconfiguration and hardware accelerators."},
    # ── Verification and Validation Core Area ────────────────────────────────
    {"slug": "ecs_formal_meth",  "name": "Formal Methods in Systems Engineering",        "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Formal specification and verification: model checking, temporal logic and theorem proving."},
    {"slug": "ecs_adv_sw_eng",   "name": "Advanced Software Engineering",                "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Software architecture, design patterns, testing strategies and quality assurance for embedded systems."},
    {"slug": "ecs_cav",          "name": "Computer-Aided Verification",                  "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Automated verification tools: model checkers, SAT/SMT solvers and symbolic execution."},
    {"slug": "ecs_runtime_verif","name": "Runtime Verification",                         "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Online monitoring, specification mining and runtime enforcement for safety-critical systems."},
    {"slug": "ecs_prog_analysis","name": "Program Analysis",                             "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Static and dynamic analysis techniques: abstract interpretation, dataflow analysis and fuzzing."},
    # ── Computing, Networking and Systems Core Area ──────────────────────────
    {"slug": "ecs_multiproc",    "name": "Advanced Multiprocessor Programming",          "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Concurrent programming, lock-free data structures and memory consistency for multicore systems."},
    {"slug": "ecs_comm_net1",    "name": "Communication Networks 1",                     "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Layered network architectures, TCP/IP protocols, routing and switching fundamentals."},
    {"slug": "ecs_iot",          "name": "Internet of Things",                           "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "IoT platforms, protocols (MQTT, CoAP), edge computing and low-power embedded networking."},
    {"slug": "ecs_net_security", "name": "Network Security",                             "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Network attack and defence: firewalls, intrusion detection, TLS and secure protocols."},
    {"slug": "ecs_gpu",          "name": "GPU Computing and Architectures",              "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "CUDA/OpenCL programming, GPU architecture and parallel algorithm design for embedded acceleration."},
    # ── Cyber-Physical Systems Core Area ────────────────────────────────────
    {"slug": "ecs_stoch_cps",    "name": "Stochastic Foundations of Cyber-Physical Systems","ects": 6,"season": "W",  "level": 2, "tags": ["technology"],                   "description": "Probability theory, stochastic processes and estimation for modelling and controlling CPS."},
    {"slug": "ecs_ctrl_sys",     "name": "Control Systems",                              "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Classical and modern control theory: stability, feedback design and state-space methods."},
    {"slug": "ecs_nonlinear",    "name": "Nonlinear Dynamic Systems and Control",        "ects": 4.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Lyapunov stability, phase-plane analysis and nonlinear control design methods."},
    {"slug": "ecs_robot_learn",  "name": "Robot Learning",                               "ects": 4.5, "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Reinforcement learning, imitation learning and sim-to-real transfer for robotic systems."},
    {"slug": "ecs_smart_grid",   "name": "Information Technology in Smart Grids",        "ects": 3,   "season": "W",  "level": 3, "tags": ["technology", "sustainability"], "description": "Communication architectures, cybersecurity and data management for smart power grids."},
    # ── Devices and Integrated Circuits Extension Area ───────────────────────
    {"slug": "ecs_mems",         "name": "Microelectromechanical Systems (MEMS)",        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "MEMS fabrication, transduction principles and applications in inertial, pressure and flow sensors."},
    {"slug": "ecs_proc_tech",    "name": "Microelectronics, Photonics & Microsystem Process Tech","ects": 3,"season": "W","level": 2,"tags": ["technology"],                "description": "Fabrication processes for microelectronic, photonic and microsystem devices: lithography, deposition and etching."},
    {"slug": "ecs_nanoelectron", "name": "Nanoelectronics",                              "ects": 3,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Quantum transport, nanoscale device physics and emerging nanoelectronic technologies."},
    # ── Digital Signal Processing Extension Area ─────────────────────────────
    {"slug": "ecs_sig_proc1",    "name": "Signal Processing 1",                          "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Discrete-time signal processing: sampling, DFT, FIR/IIR filter design and spectral analysis."},
    {"slug": "ecs_sig_proc2",    "name": "Signal Processing 2",                          "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced signal processing: multirate systems, adaptive filters and time-frequency analysis."},
    {"slug": "ecs_prob_ml",      "name": "Probabilistic Machine Learning",               "ects": 3,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Bayesian inference, Gaussian processes and probabilistic graphical models for signal and data analysis."},
    # ── Automation and Robotics Extension Area ───────────────────────────────
    {"slug": "ecs_it_automation","name": "Information Technology in Automation",         "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Industrial communication, SCADA systems and IT architectures for automated production systems."},
    {"slug": "ecs_mobile_rob2",  "name": "Mobile Robotics",                              "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Simultaneous localisation and mapping, path planning and multi-robot coordination."},
    {"slug": "ecs_machine_vis",  "name": "Machine Vision",                               "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Industrial image processing: feature extraction, object recognition and 3D vision for automation."},
    {"slug": "ecs_mechatronics", "name": "Mechatronic Systems",                          "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Integration of mechanics, electronics and control in mechatronic system design."},
    {"slug": "ecs_robot_found",  "name": "Foundations of Robotics",                      "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Robot kinematics, dynamics, trajectory planning and manipulator control."},
    {"slug": "ecs_robot_vision", "name": "Robot Vision: Selected Topics",                "ects": 6,   "season": "WS", "level": 3, "tags": ["technology"],                   "description": "Advanced vision for robotics: deep learning for perception, visual odometry and scene understanding."},
    {"slug": "ecs_3d_vision",    "name": "3D Vision",                                    "ects": 6,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Stereo vision, structured light, depth sensors and 3D reconstruction for robotic perception."},
    {"slug": "ecs_ml_visual",    "name": "Machine Learning for Visual Computing",        "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Deep learning methods for image segmentation, object detection and scene classification."},
    {"slug": "ecs_gen_ai",       "name": "Generative AI",                                "ects": 6,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Generative models: VAEs, GANs, diffusion models and large language model architectures."},
    {"slug": "ecs_ai_ethics",    "name": "AI Ethics",                                    "ects": 6,   "season": "WS", "level": 3, "tags": ["technology"],                   "description": "Fairness, accountability, transparency and safety in AI systems for embedded and autonomous applications."},
]


# ── Quantum Information Science and Technology 066 558 modules ───────────────
QIST558_MODULES = [
    # ── Quantum Physics: Foundations (compulsory) ────────────────────────────
    {"slug": "qist_intro_qp",    "name": "Intro to Quantum Physics: Basic Concepts",     "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Entry-level quantum mechanics: wave-particle duality, Hilbert space, observables and measurement."},
    {"slug": "qist_qp_found",    "name": "Quantum Physics: Basic Concepts and Foundations","ects": 7, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Advanced quantum mechanics: state spaces, entanglement, density matrices and quantum dynamics."},
    # ── Quantum Physics (electives) ──────────────────────────────────────────
    {"slug": "qist_atomic",      "name": "Atomic & Molecular Physics, Spectroscopy & Quantum Metrology","ects": 3,"season": "W","level": 2,"tags": ["technology"],          "description": "Atomic structure, spectroscopic techniques and precision quantum measurement methods."},
    {"slug": "qist_atoms_light", "name": "Atoms – Light – Matter Waves",                 "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Laser-atom interactions, matter-wave optics and ultracold atomic physics."},
    {"slug": "qist_ml_physics",  "name": "Machine Learning in Physics",                  "ects": 5,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Neural networks and ML techniques applied to quantum systems, phase transitions and data analysis."},
    {"slug": "qist_macroscopic", "name": "Macroscopic Quantum Systems",                  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Superconductivity, superfluidity, BEC and other macroscopic quantum phenomena."},
    {"slug": "qist_q_optics1",   "name": "Quantum Optics I",                             "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Quantisation of the electromagnetic field, coherent states, squeezed light and photodetection."},
    {"slug": "qist_q_field",     "name": "Quantum Field Theory for Many-Body Systems",   "ects": 5,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Second quantisation, Green functions and field-theoretic methods for condensed matter systems."},
    {"slug": "qist_optomech",    "name": "Quantum Optomechanics",                        "ects": 6,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Cavity optomechanics: radiation pressure, cooling to the ground state and quantum transduction."},
    {"slug": "qist_q_thermo1",   "name": "Quantum Thermodynamics I",                     "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Laws of thermodynamics at quantum scales, work, heat and entropy in quantum processes."},
    {"slug": "qist_open_sys",    "name": "Theory of Open Quantum Systems",               "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Lindblad master equations, decoherence, quantum channels and non-Markovian dynamics."},
    {"slug": "qist_q_sim",       "name": "Quantum Simulation",                           "ects": 6,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Digital and analogue quantum simulators for many-body physics, lattice models and chemistry."},
    # ── Quantum Technology & Devices: Foundations (compulsory) ──────────────
    {"slug": "qist_intro_qtd",   "name": "Intro to Quantum Technology & Devices: Platforms","ects": 3,"season": "W",  "level": 1, "tags": ["technology"],                   "description": "Survey of experimental quantum platforms: superconducting qubits, trapped ions, photonics and NV centres."},
    {"slug": "qist_qtd_exp",     "name": "Quantum Technology & Devices: Experimental Techniques","ects": 7,"season": "W","level": 1,"tags": ["technology"],                  "description": "Advanced experimental techniques for quantum hardware: cryogenics, laser systems and microwave control."},
    # ── Quantum Technology & Devices (electives) ────────────────────────────
    {"slug": "qist_adv_qelec",   "name": "Advanced Quantum Electronics",                 "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Quantum noise in circuits, Josephson junctions, parametric amplification and superconducting qubits."},
    {"slug": "qist_ctrl_qs",     "name": "Control in Quantum Science: Theoretic Concepts","ects": 6, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Optimal control, pulse shaping and feedback control for quantum systems."},
    {"slug": "qist_solid2",      "name": "Solid State Physics II",                       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Band structure, Fermi surfaces, magnetism and superconductivity in crystalline solids."},
    {"slug": "qist_mems_qsens",  "name": "MEMS/NEMS Quantum Sensing",                    "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Nanomechanical resonators as quantum sensors: force, mass and magnetic field detection at quantum limits."},
    {"slug": "qist_semi_laser",  "name": "Modeling and Design of Semiconductor Lasers",  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Rate equations, gain spectra and design principles of semiconductor laser diodes and VCSELs."},
    {"slug": "qist_nano_phot",   "name": "Nano-Photonics",                               "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Nanoscale light-matter interaction: plasmonics, photonic crystals and nanoantennas."},
    {"slug": "qist_opt_metro",   "name": "Optical Precision Metrology",                  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Optical interferometry, frequency combs and atomic clocks for precision measurement."},
    {"slug": "qist_photon_qtech","name": "Photonic Quantum Technologies",                "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Photonic qubits, linear optical quantum computing, quantum key distribution and entanglement sources."},
    {"slug": "qist_photonics2",  "name": "Photonics 2",                                  "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced photonics: waveguide devices, nonlinear optics and integrated quantum photonic circuits."},
    {"slug": "qist_q_tech1",     "name": "Quantum Technology I",                         "ects": 3,   "season": "WS", "level": 2, "tags": ["technology"],                   "description": "Quantum sensing, quantum communication and early-stage quantum computing hardware platforms."},
    {"slug": "qist_q_tech2",     "name": "Quantum Technology II",                        "ects": 3,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Advanced quantum hardware: error correction, fault tolerance and near-term quantum advantage."},
    {"slug": "qist_q_eng",       "name": "Quantum Engineering",                          "ects": 6,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Engineering quantum devices: design, fabrication, characterisation and integration of quantum hardware."},
    {"slug": "qist_ultrafast",   "name": "Ultrafast Lasers",                             "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Ultrashort pulse generation, amplification and characterisation; attosecond physics and applications."},
    # ── Quantum Information & Computing: Foundations (compulsory) ───────────
    {"slug": "qist_intro_qc",    "name": "Intro to Quantum Computing, Complexity & Algorithmics","ects": 3,"season": "W","level": 1,"tags": ["technology"],                 "description": "Quantum circuit model, basic quantum algorithms (Grover, Shor) and computational complexity."},
    {"slug": "qist_qc_complex",  "name": "Quantum Computing, Complexity & Algorithmics", "ects": 7,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Advanced quantum algorithms, BQP, QMA complexity classes and quantum speedups."},
    # ── Quantum Information & Computing (electives) ──────────────────────────
    {"slug": "qist_q_sw",        "name": "Algorithms and Software in Quantum Computing", "ects": 4.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Quantum programming frameworks (Qiskit, Cirq), quantum software stack and noise mitigation."},
    {"slug": "qist_hybrid",      "name": "Hybrid Quantum–Classical Systems",             "ects": 6,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Variational quantum algorithms, QAOA and hybrid classical-quantum optimization workflows."},
    {"slug": "qist_num_qc",      "name": "Numerical Analysis on Quantum Computers",      "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Quantum linear algebra, quantum Monte Carlo and numerical methods for quantum simulation."},
    {"slug": "qist_q_info1",     "name": "Quantum Information Theory I",                 "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Quantum entropy, mutual information, channel capacity and resource theories in quantum information."},
    {"slug": "qist_q_info2",     "name": "Quantum Information Theory II",                "ects": 3,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Advanced quantum information: error-correcting codes, fault tolerance and quantum Shannon theory."},
    {"slug": "qist_q_comm",      "name": "Quantum Communication and Security",           "ects": 4.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "QKD protocols (BB84, E91), quantum networks, device-independent security and quantum internet."},
    {"slug": "qist_qc_arch",     "name": "Quantum Computing Architectures",              "ects": 4.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Physical qubit implementations, connectivity graphs, compilation and hardware-aware optimisation."},
    {"slug": "qist_q_alg",       "name": "Introduction to Quantum Algorithms",           "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Phase estimation, quantum Fourier transform, HHL and quantum walk algorithms."},
    # ── Scientific Work ──────────────────────────────────────────────────────
    {"slug": "qist_seminar",     "name": "QIST Seminar",                                 "ects": 3,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "Research seminar: presentation and critical discussion of current quantum science literature."},
    {"slug": "qist_praktikum",   "name": "QIST Praktikum (Lab Course)",                  "ects": 5,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Hands-on laboratory work in a chosen experimental or computational quantum research group."},
    {"slug": "qist_project",     "name": "QIST Research Project",                        "ects": 10,  "season": "WS", "level": 3, "tags": ["technology"],                   "description": "Extended research project in quantum sensing, quantum optics, quantum computing or quantum thermodynamics.", "special": True},
]


# ── Environmental Engineering 066 566 modules ────────────────────────────────
ENV566_MODULES = [
    # ── Core Foundations (Vertiefende Grundlagen) ────────────────────────────
    {"slug": "env_earth_obs",    "name": "Introduction to Earth Observation",            "ects": 1.5, "season": "W",  "level": 1, "tags": ["technology", "sustainability"], "description": "Satellite and aerial remote sensing fundamentals for environmental monitoring."},
    {"slug": "env_geovis",       "name": "GeoVisualization",                             "ects": 2,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Cartographic and interactive visualisation methods for geospatial environmental data."},
    {"slug": "env_fuel_energy",  "name": "Fuel & Energy Technology",                     "ects": 3,   "season": "S",  "level": 1, "tags": ["technology", "sustainability"], "description": "Combustion processes, fuel characterisation and energy conversion technologies."},
    {"slug": "env_risk_climate", "name": "Risk and Climate Impact",                      "ects": 3,   "season": "W",  "level": 1, "tags": ["sustainability"],               "description": "Climate risk assessment, vulnerability analysis and infrastructure resilience planning."},
    {"slug": "env_hydrology2",   "name": "Engineering Hydrology 2",                      "ects": 2.5, "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Advanced hydrological modelling, flood frequency analysis and catchment management."},
    {"slug": "env_econ_assess",  "name": "Environmental and Economic Assessment",        "ects": 3,   "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Life cycle assessment, environmental cost-benefit analysis and sustainability indicators."},
    {"slug": "env_resource_mgmt","name": "Resource Management",                          "ects": 2,   "season": "S",  "level": 1, "tags": ["sustainability"],               "description": "Sustainable management of natural resources: materials, water and energy flows."},
    {"slug": "env_ethics",       "name": "Environmental Ethics",                         "ects": 3,   "season": "S",  "level": 1, "tags": ["sustainability"],               "description": "Ethical frameworks for environmental decision-making, intergenerational equity and ecological values."},
    # ── Track: Geodata Acquisition & Processing ──────────────────────────────
    {"slug": "env_appl_eo",      "name": "Applied Earth Observation",                    "ects": 3,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Satellite image analysis for land cover, vegetation mapping and environmental change detection."},
    {"slug": "env_climate_rs",   "name": "Climate and Environmental Remote Sensing",     "ects": 3,   "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Remote sensing for climate variables: temperature, soil moisture, snow cover and carbon stocks."},
    {"slug": "env_adv_gis",      "name": "Advanced GIS",                                 "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Spatial analysis, geostatistics and big geodata processing for environmental applications."},
    {"slug": "env_em_methods",   "name": "Exploration with Electric & EM Methods",       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Geophysical electrical and electromagnetic methods for subsurface environmental investigation."},
    {"slug": "env_seismic",      "name": "Seismic Methods in Near-Surface Geophysics",   "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Seismic refraction and reflection for shallow subsurface characterisation and contamination mapping."},
    {"slug": "env_biogeo",       "name": "Biogeophysics and Environmental Geophysics",   "ects": 1.5, "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Geophysical methods for ecosystem monitoring and environmental geophysics applications."},
    {"slug": "env_global_chg",   "name": "Global Change Monitoring",                     "ects": 3,   "season": "W",  "level": 2, "tags": ["sustainability"],               "description": "Earth observation data for monitoring global environmental change, deforestation and sea level."},
    {"slug": "env_model_data",   "name": "Model-Data Integration in Earth System Science","ects": 3,  "season": "W",  "level": 3, "tags": ["technology", "sustainability"], "description": "Data assimilation methods combining satellite observations with earth system models."},
    # ── Track: Environmental Risk – Air Quality & Climate ────────────────────
    {"slug": "env_proc_chem",    "name": "Process Analytical Chemistry",                 "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Analytical measurement techniques for process monitoring in environmental and industrial settings."},
    {"slug": "env_env_chem",     "name": "Environmental Chemistry and Analytics",        "ects": 3,   "season": "W",  "level": 1, "tags": ["technology", "sustainability"], "description": "Fate and transport of pollutants in air, water and soil; analytical methods for environmental monitoring."},
    {"slug": "env_air_polln",    "name": "Air Pollution Control Techniques",             "ects": 3,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Technical measures for reducing air pollutant emissions from stationary and mobile sources."},
    {"slug": "env_dust_sep",     "name": "Dust Separation",                              "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Particulate matter separation technologies: cyclones, filters, electrostatic precipitators and scrubbers."},
    {"slug": "env_biomass_therm","name": "Thermal Biomass Utilization",                  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Combustion, gasification and pyrolysis of biomass for heat and power generation."},
    {"slug": "env_renew_econ",   "name": "Renewable Energy System Economics",            "ects": 3,   "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Economic modelling, policy instruments and market design for renewable energy systems."},
    # ── Track: Environmental Risk – Water ────────────────────────────────────
    {"slug": "env_water_model",  "name": "Modelling and Simulation in Water Resource Systems","ects": 4,"season": "W", "level": 2, "tags": ["technology", "sustainability"], "description": "Hydrodynamic and water quality models for rivers, lakes and reservoirs."},
    {"slug": "env_gw_model",     "name": "Groundwater Modelling",                        "ects": 4,   "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Numerical groundwater flow and transport modelling for contamination assessment and remediation."},
    {"slug": "env_water_qual",   "name": "Health-Related Water Quality & Urban Water Management","ects": 2,"season": "S","level": 2,"tags": ["sustainability"],              "description": "Drinking water standards, pathogens, and integrated urban water cycle management."},
    {"slug": "env_river_mgmt",   "name": "Water and River Basin Management",             "ects": 3,   "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Integrated river basin management, EU Water Framework Directive and flood risk management."},
    {"slug": "env_hydrometry",   "name": "Hydrometry",                                   "ects": 2,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Field measurement methods for streamflow, water levels and sediment transport."},
    {"slug": "env_ecohyd",       "name": "Ecohydraulic Engineering",                     "ects": 2,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Hydraulic design for ecological connectivity, fish passes and river restoration."},
    # ── Track: Resource Management & Urban Water ─────────────────────────────
    {"slug": "env_waste_mgmt",   "name": "Waste Management and Disposal Technology",     "ects": 2,   "season": "S",  "level": 1, "tags": ["sustainability"],               "description": "Municipal and industrial solid waste management: collection, treatment and disposal strategies."},
    {"slug": "env_recycling",    "name": "Recycling",                                    "ects": 3,   "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Material recycling processes for plastics, metals, paper and construction materials."},
    {"slug": "env_drinking_wtr", "name": "Drinking Water Treatment",                     "ects": 2,   "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Unit processes in drinking water treatment: coagulation, filtration, disinfection and softening."},
    {"slug": "env_wastewater",   "name": "Wastewater Treatment",                         "ects": 2.5, "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Biological, chemical and physical processes in municipal and industrial wastewater treatment."},
    {"slug": "env_anaerobic",    "name": "Anaerobic Industrial Wastewater & Sludge Treatment","ects": 2,"season": "W","level": 2, "tags": ["technology", "sustainability"], "description": "Anaerobic digestion, biogas production and resource recovery from wastewater and sludge."},
    {"slug": "env_stormwater",   "name": "Storm Water Treatment and Pollution Simulation","ects": 2.5, "season": "W", "level": 2, "tags": ["technology", "sustainability"], "description": "Urban stormwater quality, combined sewer overflow management and pollution load modelling."},
    {"slug": "env_mat_flow",     "name": "Material Flow Analysis",                       "ects": 1.5, "season": "W",  "level": 2, "tags": ["sustainability"],               "description": "Quantitative tracking of materials and substances through technosphere and environment."},
    # ── Supplementary & Cross-cutting ────────────────────────────────────────
    {"slug": "env_green_chem",   "name": "Green Chemistry",                              "ects": 3,   "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Principles of green chemistry for reducing hazardous substances in industrial processes."},
    {"slug": "env_sust_proc",    "name": "Design and Assessment of Sustainable Processes","ects": 3,  "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Systematic methods for designing and evaluating industrial processes for sustainability."},
    {"slug": "env_appl_ml",      "name": "Applied ML in Civil & Environmental Engineering","ects": 3, "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Machine learning applications for environmental data analysis, prediction and optimisation."},
    {"slug": "env_urban_mining", "name": "Urban Mining",                                 "ects": 3,   "season": "S",  "level": 2, "tags": ["sustainability"],               "description": "Extraction of secondary raw materials from the built environment and anthropogenic material stocks."},
    {"slug": "env_geotherm",     "name": "Geothermal Energy",                            "ects": 2,   "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Geothermal resources, shallow and deep systems, heat pump technology and district heating."},
    {"slug": "env_env_law",      "name": "Environmental and Spatial Impact Assessment",  "ects": 3,   "season": "W",  "level": 2, "tags": ["sustainability"],               "description": "EIA and SEA procedures, legal frameworks and participation processes in Austria and the EU."},
]


# ── Computational Science and Engineering 066 646 modules ────────────────────
CSE646_MODULES = [
    # ── Computer Science (compulsory) ────────────────────────────────────────
    {"slug": "cse_multiproc",    "name": "Advanced Multiprocessor Programming",          "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Lock-free data structures, memory models and concurrent algorithm design for multicore systems."},
    {"slug": "cse_manycore",     "name": "Computational Science on Many-Core Architectures","ects": 3,"season": "W",  "level": 1, "tags": ["technology"],                   "description": "GPU and accelerator programming for scientific simulation workloads."},
    {"slug": "cse_hpc",          "name": "High Performance Computing",                   "ects": 4.5, "season": "W",  "level": 2, "tags": ["technology"],                   "description": "HPC architectures, MPI/OpenMP programming, performance profiling and scalability analysis."},
    {"slug": "cse_cpp",          "name": "Advanced Programming with C++",                "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Modern C++ for scientific computing: templates, memory management and performance optimisation."},
    {"slug": "cse_python",       "name": "Scientific Programming with Python",           "ects": 2,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "NumPy, SciPy, Matplotlib and scientific Python ecosystem for computational workflows."},
    # ── Scientific Computing (compulsory) ────────────────────────────────────
    {"slug": "cse_intro_cse",    "name": "Introduction to Computational Science & Engineering","ects": 2,"season": "W","level": 1,"tags": ["technology"],                   "description": "Overview of CSE: modelling, simulation pipelines and verification/validation methodology."},
    {"slug": "cse_num_sim1",     "name": "Numerical Simulation and Scientific Computing I","ects": 6, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Finite difference and finite element methods, time integration and error analysis for PDEs."},
    {"slug": "cse_num_sim2",     "name": "Numerical Simulation and Scientific Computing II","ects": 6,"season": "S",  "level": 2, "tags": ["technology"],                   "description": "Advanced discretisation methods, iterative solvers and scientific software engineering."},
    # ── Applied Mathematics (compulsory) ─────────────────────────────────────
    {"slug": "cse_appl_math",    "name": "Applied Mathematics Foundations",              "ects": 6,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Functional analysis, linear algebra, approximation theory and mathematical tools for CSE."},
    {"slug": "cse_num_comp",     "name": "Numerical Computation",                        "ects": 6,   "season": "WS", "level": 1, "tags": ["technology"],                   "description": "Floating-point arithmetic, linear systems, eigenvalue problems and numerical integration."},
    {"slug": "cse_pde_methods",  "name": "Numerical Methods for PDEs",                  "ects": 7,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Finite element, finite volume and spectral methods for elliptic, parabolic and hyperbolic PDEs."},
    # ── SB: Computational Bionics ────────────────────────────────────────────
    {"slug": "cse_comp_bionics", "name": "Computational Bionics",                        "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Computational modelling of biological systems: neural networks, biomechanics and physiological models."},
    {"slug": "cse_biomechanics", "name": "Introduction to Biomechanics",                 "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Mechanics applied to biological structures: musculoskeletal loading, joint forces and tissue deformation."},
    {"slug": "cse_comp_biom2",   "name": "Computational Biomechanics",                   "ects": 5,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "FEM and multibody simulation of the musculoskeletal system and implant biomechanics."},
    {"slug": "cse_tissue_biom",  "name": "Tissue Biomechanics",                          "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Constitutive modelling of soft and hard biological tissues: bone, cartilage, tendons and skin."},
    {"slug": "cse_multiscale",   "name": "Multiscale Material Modelling",                "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Scale-bridging methods from atomistic to continuum for biological and engineering materials."},
    # ── SB: Computational Building Science ───────────────────────────────────
    {"slug": "cse_build_num1",   "name": "Advanced Numerical Methods in Building Science 1","ects": 3.5,"season": "S","level": 2, "tags": ["technology"],                   "description": "FEM and CFD methods for heat transfer, airflow and energy simulation in buildings."},
    {"slug": "cse_build_sci",    "name": "Foundations of Building Science",              "ects": 3,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Building physics: heat, moisture, acoustics and energy performance fundamentals."},
    {"slug": "cse_digital_twin", "name": "Introduction to Digital Twins for Buildings",  "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Digital twin concepts for buildings and cities: sensor integration and lifecycle simulation."},
    {"slug": "cse_build_num2",   "name": "Advanced Numerical Methods in Building Science 2","ects": 3.5,"season": "W","level": 3, "tags": ["technology"],                   "description": "Multi-physics simulation for urban microclimate, daylight and advanced energy modelling."},
    # ── SB: Computational Chemistry and Materials Science ────────────────────
    {"slug": "cse_theo_chem",    "name": "Introduction to Theoretical Chemistry",        "ects": 4.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Quantum chemistry foundations: Hartree-Fock, DFT and post-HF methods."},
    {"slug": "cse_atom_model",   "name": "Atomistic Materials Modelling",                "ects": 3,   "season": "WS", "level": 2, "tags": ["technology"],                   "description": "Molecular dynamics, Monte Carlo and force-field methods for materials simulation."},
    {"slug": "cse_comp_mat",     "name": "Computational Materials Science",              "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Ab-initio calculations, DFT codes and computational prediction of materials properties."},
    {"slug": "cse_solid_chem",   "name": "Physical and Theoretical Solid State Chemistry","ects": 4.5,"season": "S",  "level": 2, "tags": ["technology"],                   "description": "Bonding theory, crystal field theory and computational modelling of solid-state reactions."},
    {"slug": "cse_cond_matter",  "name": "Simulations of Condensed Matter",              "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Classical and quantum simulation techniques for liquids, glasses and crystalline materials."},
    # ── SB: Computational Electronics ────────────────────────────────────────
    {"slug": "cse_fem_solid",    "name": "Intro to FEM in Solid Mechanics",              "ects": 3,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Finite element method applied to structural and mechanical problems in engineering."},
    {"slug": "cse_semi_phys",    "name": "Introduction to Semiconductor Physics and Devices","ects": 4,"season": "W",  "level": 1, "tags": ["technology"],                   "description": "Carrier statistics, transport equations and device simulation of MOSFETs, diodes and bipolar transistors."},
    {"slug": "cse_fem_multiphys","name": "Finite Element Methods for Multi-Physics I",   "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Coupled FEM formulations for electromechanical, thermoelectric and magnetomechanical problems."},
    {"slug": "cse_semi_sensors", "name": "Semiconductor Sensors",                        "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Sensing principles and simulation of silicon-based pressure, temperature and chemical sensors."},
    {"slug": "cse_semi_fab",     "name": "Simulation of Semiconductor Device Fabrication","ects": 4,  "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Process simulation: diffusion, implantation, oxidation and lithography modelling."},
    {"slug": "cse_mems_sim",     "name": "Theory, Modelling and Simulation of MEMS/NEMS","ects": 3,  "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Analytical and numerical models for microelectromechanical and nanoelectromechanical devices."},
    # ── SB: Computational Fluid Dynamics and Acoustics ────────────────────────
    {"slug": "cse_fluid_fund",   "name": "Fundamentals in Fluid Mechanics",              "ects": 5,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Continuum mechanics, Navier-Stokes equations and foundational CFD methodology."},
    {"slug": "cse_cfd_turb",     "name": "Numerical Methods for Fluid Dynamics",         "ects": 5,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Finite volume and spectral methods for incompressible and compressible flow simulation."},
    {"slug": "cse_comp_aero",    "name": "Computational Aerodynamics",                   "ects": 5,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Panel methods, Euler and RANS solvers for aerodynamic shape analysis and optimisation."},
    {"slug": "cse_turb_cfd",     "name": "Numerical Modelling of Turbulent Flows",       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "RANS, LES and DNS approaches for turbulence modelling in engineering applications."},
    # ── SB: Computational Informatics ────────────────────────────────────────
    {"slug": "cse_adv_db",       "name": "Advanced Database Systems",                    "ects": 6,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Query optimisation, distributed databases, NoSQL systems and data-intensive applications."},
    {"slug": "cse_adv_regress",  "name": "Advanced Methods for Regression and Classification","ects": 4.5,"season": "W","level": 2,"tags": ["technology"],                  "description": "Ensemble methods, kernel machines, Gaussian processes and Bayesian learning for engineering data."},
    {"slug": "cse_deep_learn",   "name": "Applied Deep Learning",                        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Deep neural network architectures applied to regression, classification and scientific computing."},
    {"slug": "cse_machine_learn","name": "Machine Learning",                             "ects": 4.5, "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Supervised and unsupervised ML: decision trees, SVMs, clustering and dimensionality reduction."},
    {"slug": "cse_algorithmics", "name": "Algorithmics",                                 "ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Advanced algorithm design: graph algorithms, randomised methods and approximation schemes."},
    {"slug": "cse_gpu_comp",     "name": "GPU Architectures and Computing",              "ects": 6,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "CUDA programming model, GPU memory hierarchies and parallel algorithm design for scientific workloads."},
    {"slug": "cse_heuristic",    "name": "Heuristic Optimization Techniques",            "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Metaheuristics: simulated annealing, evolutionary algorithms and tabu search for combinatorial problems."},
    # ── SB: Computational Mathematics ────────────────────────────────────────
    {"slug": "cse_comp_finance", "name": "Computational Finance",                        "ects": 7.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Numerical methods for option pricing, stochastic differential equations and risk modelling."},
    {"slug": "cse_fem_tech",     "name": "FEM in Technical Applications",                "ects": 4.5, "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Practical FEM implementation for structural, thermal and electromagnetic engineering problems."},
    {"slug": "cse_pde_model",    "name": "Modelling with Partial Differential Equations","ects": 6,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Mathematical formulation of physical phenomena as PDEs: derivation, analysis and well-posedness."},
    {"slug": "cse_pde_instat",   "name": "Numerics of PDEs: Instationary Problems",      "ects": 6,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Time-dependent PDE solvers: stability, time-stepping schemes and adaptive methods."},
    {"slug": "cse_pde_optim",    "name": "Optimization with PDE Constraints",            "ects": 3.5, "season": "W",  "level": 3, "tags": ["technology"],                   "description": "PDE-constrained optimisation: optimal control, adjoint methods and shape optimisation."},
    # ── SB: Computational Mechatronics ────────────────────────────────────────
    {"slug": "cse_fem_mp2",      "name": "Finite Element Methods for Multi-Physics II",  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Advanced coupled FEM: fluid-structure interaction, piezoelectric and thermomechanical analysis."},
    {"slug": "cse_fem_impl",     "name": "Implementation of a Finite Element Program",   "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "From-scratch FEM code development: mesh generation, assembly, solvers and post-processing."},
    # ── SB: Computational Solid Mechanics ────────────────────────────────────
    {"slug": "cse_adv_fem",      "name": "Advanced Finite Element Methods",              "ects": 5,   "season": "W",  "level": 3, "tags": ["technology"],                   "description": "High-order FEM, discontinuous Galerkin, isogeometric analysis and adaptive mesh refinement."},
    {"slug": "cse_composites",   "name": "Composites Engineering",                       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Micromechanics of fibre-reinforced composites, laminate theory and progressive failure modelling."},
]


# ── Spatial Planning 066 440 modules ─────────────────────────────────────────
SP440_MODULES = [
    # ── Compulsory Module 1: Process Design & Methods (18 ECTS) ──────────────
    {"slug": "sp_methods",      "name": "Process Design & Research Methods",               "ects": 18, "season": "WS", "level": 1, "tags": ["urban", "technology"],           "description": "Methodology & process design, research & planning design, assessment & evaluation methods, qualitative methods, and quantitative spatial analysis methods."},
    # ── Compulsory Module 2: Theories, Strategies & Instruments (15 ECTS) ────
    {"slug": "sp_theories",     "name": "Theories, Strategies & Instruments",              "ects": 15, "season": "WS", "level": 1, "tags": ["urban", "management"],           "description": "Spatial planning law, land policy, strategies for sustainable & resilient spatial development, integrated development planning, and sociological theories of city, space and planning."},
    # ── Compulsory Module 3: Master Project (12 ECTS) ─────────────────────────
    {"slug": "sp_masterproject","name": "Master Project in Spatial Planning",              "ects": 12, "season": "WS", "level": 2, "tags": ["urban"],                          "special": True, "description": "Intensive project-based studio applying spatial planning theory and methods to a real planning challenge — civic, regional or international in scope."},
    # ── Optional Module 1: Global Development of Cities & Regions (18 ECTS) ──
    {"slug": "sp_global",       "name": "Elective 1 – Global Development of Cities & Regions", "ects": 18, "season": "WS", "level": 2, "tags": ["urban", "management"],      "description": "European cities in global context, strategic planning & city marketing, metropolitan transformation, trends in urban development, European spatial policy instruments."},
    # ── Optional Module 2: Rural & Alpine Spatial Planning (18 ECTS) ─────────
    {"slug": "sp_rural",        "name": "Elective 2 – Rural & Alpine Spatial Planning",   "ects": 18, "season": "WS", "level": 2, "tags": ["urban", "sustainability"],        "description": "Landscape, infrastructure & settlement development; rural planning processes; village renewal; nature conservation; natural hazard management; tourism; alpine spatial development."},
    # ── Optional Module 3: City & Landscape — Planning & Intervention (18 ECTS)
    {"slug": "sp_citylandscape","name": "Elective 3 – City & Landscape: Planning & Intervention Practice", "ects": 18, "season": "WS", "level": 2, "tags": ["urban", "design"], "description": "Design studio for city and landscape — spatial design, planning discourse, urban climate adaptation, ethics of planning, and urban shrinkage in international context."},
    # ── Optional Module 4: Mobility & Energy Spatial Planning (18 ECTS) ──────
    {"slug": "sp_mobility",     "name": "Elective 4 – Mobility & Energy Spatial Planning","ects": 18, "season": "WS", "level": 2, "tags": ["urban", "sustainability"],        "description": "Mobility & mobility management, local mobility & new forms of mobility, integrated spatial & energy planning, transport modelling, energy & climate analysis, resilience, positive energy districts."},
    # ── Optional Module 5: Society, Everyday Life & Space (18 ECTS) ──────────
    {"slug": "sp_society",      "name": "Elective 5 – Society, Everyday Life & Space",    "ects": 18, "season": "WS", "level": 2, "tags": ["urban"],                          "description": "Theories of space in social sciences & humanities, urban research & everyday life, poverty & socio-spatial inequality, community work, intersectionality, right to the city."},
    # ── Optional Module 6: Project Development, Assessment & Real Estate (18 ECTS)
    {"slug": "sp_realestate",   "name": "Elective 6 – Project Development & Real Estate", "ects": 18, "season": "WS", "level": 2, "tags": ["urban", "management"],           "description": "Real estate development & economics, benefit-cost analysis, economic valuation methods, sustainability assessment of mobility projects, regional & urban economics."},
    # ── Optional Module 7: Spatial Planning Law & Land Policy (18 ECTS) ──────
    {"slug": "sp_law",          "name": "Elective 7 – Spatial Planning Law & Land Policy","ects": 18, "season": "WS", "level": 2, "tags": ["urban", "management"],           "description": "Land policy, spatial planning law (incl. blue-green infrastructure), environmental & spatial impact assessment, building law, environmental protection law, administrative procedural law."},
    # ── Optional Module 8: Digital Analysis & Visualisation (18 ECTS) ────────
    {"slug": "sp_digital",      "name": "Elective 8 – Digital Analysis & Visualisation",  "ects": 18, "season": "WS", "level": 2, "tags": ["urban", "technology"],           "description": "Geo data management, spatial analysis, spatial visualisation plus electives in GIS, agent-based simulation, open-source tools, geostatistics, web mapping, cartographic interfaces, traffic modelling."},
    # ── Free Electives & Transferable Skills (9 ECTS) ─────────────────────────
    {"slug": "sp_freewahl",     "name": "Free Electives & Transferable Skills",            "ects": 9,  "season": "WS", "level": 2, "tags": ["urban"],                          "description": "Freely chosen courses and transferable skills including field trips, winter schools, and interdisciplinary seminars on regional development."},
]

# ── Technical Physics 066 461 modules ────────────────────────────────────────
TP461_MODULES = [
    # ── Compulsory subjects (35 ECTS) ─────────────────────────────────────────
    {"slug": "tp_theophys",     "name": "Theoretical Physics",                             "ects": 14, "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Electrodynamics II, Quantum Mechanics II and Statistical Physics II — the advanced theoretical core of the programme."},
    {"slug": "tp_nuclear",      "name": "Atomic, Nuclear & Particle Physics",              "ects": 8,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Atomic, nuclear and particle physics II — deep dive into subatomic structure, nuclear reactions and particle physics phenomenology."},
    {"slug": "tp_condmatter",   "name": "Condensed Matter & Analytical Methods",           "ects": 7,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Solid state physics II and physical analytics — electronic structure, magnetic phenomena and analytical characterisation of materials."},
    {"slug": "tp_numsim",       "name": "Numerical Methods & Simulation",                  "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Numerical methods and simulation — computational physics techniques for solving differential equations and modelling physical systems."},
    # ── Vertiefung 1 (12 ECTS, from one of four elective catalogues) ─────────
    {"slug": "tp_wfk_a",        "name": "Elective Cat. A – Theoretical & Mathematical Physics", "ects": 12, "season": "WS", "level": 2, "tags": ["technology"],             "description": "Advanced theoretical physics: QFT, string theory, supersymmetry, general relativity, black holes, geometry & topology, quantum chaos, cosmology, machine learning in physics, statistical field theory, and more."},
    {"slug": "tp_wfk_b",        "name": "Elective Cat. B – Atomic & Subatomic Physics",   "ects": 12, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Experimental and theoretical atomic, nuclear and particle physics: quantum optics, quantum technology, accelerator physics, neutron physics, radiation physics, LHC physics, dark matter, quantum information, and more."},
    {"slug": "tp_wfk_c",        "name": "Elective Cat. C – Condensed Matter Physics",     "ects": 12, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Solid state physics in depth: superconductivity, magnetism, surface physics, electron microscopy, thin films, strongly correlated systems, computational materials science, low-temperature physics, and more."},
    {"slug": "tp_wfk_d",        "name": "Elective Cat. D – Applied Physics",              "ects": 12, "season": "WS", "level": 2, "tags": ["technology", "sustainability"],  "description": "Applied physics breadth: nuclear engineering, plasma technology, laser applications, medical physics, radiation protection, nanotechnology, acoustics, fuel cells, archaeometry, biomedical engineering, and more."},
    # ── Vertiefung 2 (14 ECTS, same four catalogues) ─────────────────────────
    {"slug": "tp_vertiefung2",  "name": "Deepening Module 2",                              "ects": 14, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Second free-choice deepening block from the same four elective catalogues — extends or complements the first deepening module."},
    # ── Project Work 1 & 2 (20 ECTS total) ────────────────────────────────────
    {"slug": "tp_project1",     "name": "Project Work 1",                                  "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "First supervised research project chosen from 12 research module groups: Atom & Quantum Physics, Computational Materials Science, Solid State Physics, Fundamental Interactions, Nuclear & Particle Physics, Nonlinear Dynamics, Surface Physics, Extreme Scales, Soft Matter & Biophysics, Spectroscopy, Radiation Physics, or Technologies."},
    {"slug": "tp_project2",     "name": "Project Work 2",                                  "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Second supervised research project — deepens expertise in the chosen group or explores a second research area from the same catalogue."},
    # ── Soft Skills & Free Electives ──────────────────────────────────────────
    {"slug": "tp_softskills",   "name": "Soft Skills & Free Electives",                    "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Transferable skills, science communication, and freely chosen electives from the Technical Physics catalogue or ATHENS programme."},
]

# ── Physical Energy and Measurement Engineering 066 460 modules ──────────────
PEME460_MODULES = [
    # ── Compulsory Foundations ────────────────────────────────────────────────
    {"slug": "pe_atoms",        "name": "Atoms, Molecules & Solids",                       "ects": 8,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Atomic & molecular physics with spectroscopy (quantum metrology) and physical chemistry."},
    {"slug": "pe_fluido",       "name": "Fluid Mechanics & Thermodynamics",                "ects": 8,  "season": "WS", "level": 1, "tags": ["technology", "sustainability"],  "description": "Fluid mechanics for physicists and thermodynamics in power engineering."},
    {"slug": "pe_dataanalysis",  "name": "Data Analysis",                                  "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Statistics & probability theory, signal detection & analysis techniques, and electronic data processing for experiments."},
    # ── Focus Area: Physical Energy Technology (6 ECTS) ──────────────────────
    {"slug": "pe_energy",       "name": "Physical Energy Technology",                      "ects": 6,  "season": "WS", "level": 2, "tags": ["technology", "sustainability"],  "description": "Energy sources: physical & technical basics; nuclear engineering I; energy transmission & high-voltage technology."},
    # ── Focus Area: Physical Measurement Technology (6 ECTS) ─────────────────
    {"slug": "pe_measurement",  "name": "Physical Measurement Technology",                 "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Physical measurement technique II, modern sensor technologies, and physical analytics."},
    # ── Vertiefung (deepening modules, 31 ECTS) ───────────────────────────────
    {"slug": "pe_vertiefung1",  "name": "Deepening Module 1",                              "ects": 16, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "First free-choice deepening block from the bound elective catalogues — Physical Energy Technology or Physical Measurement Technology."},
    {"slug": "pe_vertiefung2",  "name": "Deepening Module 2",                              "ects": 15, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Second free-choice deepening block from the bound elective catalogues — covers areas such as nuclear engineering, plasma physics, electrochemical energy, smart grids, sensors, radiation physics, electron microscopy, quantum technologies, spectroscopy, and more."},
    # ── Project Work ──────────────────────────────────────────────────────────
    {"slug": "pe_project1",     "name": "Project Work 1",                                  "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "First supervised research project (Projektarbeit) — chosen from one of the nine research module groups: Atom & Quantum Physics, Computational Materials Science, Solid State Physics, Fundamental Interactions, Nuclear & Particle Physics, Nonlinear Dynamics, Surface Physics, Extreme Scales, Soft Matter & Biophysics, Spectroscopy, Radiation Physics, or Technologies."},
    {"slug": "pe_project2",     "name": "Project Work 2",                                  "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Second supervised research project (Projektarbeit) — deepens expertise in the chosen research group or explores a second research area."},
    # ── Soft Skills & Free Electives ──────────────────────────────────────────
    {"slug": "pe_softskills",   "name": "Soft Skills & Free Electives",                    "ects": 12, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Transferable skills, scientific presentation & publishing, and freely chosen courses including ATHENS programme or visiting professor offerings."},
]

# ── Financial and Actuarial Mathematics 066 405 modules ──────────────────────
FAM405_MODULES = [
    # ── Foundations ──────────────────────────────────────────────────────────
    {"slug": "fam_stochana",    "name": "Foundations – Stochastic Analysis 1",             "ects": 7,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Stochastic analysis in financial and actuarial mathematics 1 — Itô calculus, stochastic differential equations and martingale theory."},
    {"slug": "fam_methods",     "name": "Foundations – Analysis & Applied Methods",        "ects": 16, "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Advanced probability, discrete methods, functional analysis 1, game theory, complex analysis, nonlinear optimisation, PDEs and topics in analysis — the broad mathematical toolkit for financial modelling."},
    # ── Advanced Financial & Actuarial Mathematics (core, 25 ECTS) ───────────
    {"slug": "fam_mathfin2",    "name": "Advanced Financial Mathematics – Math Finance 2", "ects": 10, "season": "S",  "level": 2, "tags": ["technology", "management"],       "description": "Mathematical finance 2: continuous-time models — Black-Scholes, diffusion processes, incomplete markets and exotic derivatives."},
    {"slug": "fam_riskman",     "name": "Advanced Financial Mathematics – Risk Management","ects": 6,  "season": "S",  "level": 2, "tags": ["technology", "management"],       "description": "Risk management in finance and insurance — VaR, CVaR, coherent risk measures, stress testing and regulatory frameworks."},
    {"slug": "fam_stochctrl",   "name": "Advanced Financial Mathematics – Stochastic Control", "ects": 5, "season": "WS", "level": 2, "tags": ["technology"],                 "description": "Stochastic control theory — Hamilton-Jacobi-Bellman equations, optimal stopping and applications in portfolio optimisation."},
    {"slug": "fam_ruin",        "name": "Advanced Financial Mathematics – Risk & Ruin Theory", "ects": 8, "season": "WS", "level": 2, "tags": ["technology", "management"],   "description": "Risk and ruin theory — Cramér-Lundberg model, ruin probability bounds, reinsurance and dividend strategies."},
    # ── Financial Mathematics Stream (14 ECTS) ────────────────────────────────
    {"slug": "fam_credit",      "name": "Financial Stream – Credit Risk & Derivatives",   "ects": 4,  "season": "S",  "level": 2, "tags": ["technology", "management"],       "description": "Credit risk models and derivatives — structural and reduced-form credit models, CDOs and credit default swaps."},
    {"slug": "fam_rates",       "name": "Financial Stream – Interest Rate Models",        "ects": 4,  "season": "WS", "level": 2, "tags": ["technology", "management"],       "description": "Interest rate models and derivatives — short-rate models, HJM framework, LIBOR market model and cap/floor/swaption pricing."},
    {"slug": "fam_stochana2",   "name": "Financial Stream – Stochastic Analysis 2",       "ects": 6,  "season": "S",  "level": 2, "tags": ["technology"],                    "description": "Stochastic analysis 2 — advanced SDEs, Malliavin calculus and applications in mathematical finance."},
    # ── Actuarial Mathematics Stream (15 ECTS) ────────────────────────────────
    {"slug": "fam_actmodel",    "name": "Actuarial Stream – Actuarial Modelling",          "ects": 3,  "season": "WS", "level": 2, "tags": ["technology", "management"],       "description": "Actuarial modelling — classical and modern actuarial risk models, reserving and solvency frameworks."},
    {"slug": "fam_lifeins",     "name": "Actuarial Stream – Advanced Life Insurance Maths","ects": 4,  "season": "S",  "level": 2, "tags": ["technology", "management"],       "description": "Advanced life insurance mathematics — multi-state models, unit-linked products and with-profits reserving."},
    {"slug": "fam_regclass",    "name": "Actuarial Stream – Advanced Regression & Classification", "ects": 5, "season": "WS", "level": 2, "tags": ["technology"],           "description": "Advanced methods for regression and classification — GLMs for insurance pricing, gradient boosting and neural network applications."},
    {"slug": "fam_statins",     "name": "Actuarial Stream – Statistical Methods in Insurance", "ects": 4, "season": "WS", "level": 2, "tags": ["technology", "management"],  "description": "Statistical methods in insurance — claims reserving, credibility theory, generalised linear models in non-life insurance."},
    # ── Subject Specific Electives (26.5 ECTS) ────────────────────────────────
    {"slug": "fam_electives",   "name": "Subject Specific Electives",                      "ects": 27, "season": "WS", "level": 2, "tags": ["technology", "management"],       "description": "Elective pool: financial markets & intermediation, Mathematical Finance 1 (discrete models), life & health insurance mathematics, and non-life insurance mathematics."},
]

# ── Statistics – Probability – Mathematics in Economics 066 395 modules ───────
SPME395_MODULES = [
    # ── Foundations (17 ECTS) ─────────────────────────────────────────────────
    {"slug": "sp_fa1",          "name": "Foundations – Functional Analysis 1",             "ects": 9,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Functional Analysis 1 — normed spaces, Banach and Hilbert spaces, bounded operators; the mathematical backbone for probability and statistics."},
    {"slug": "sp_timeseries",   "name": "Foundations – Stationary Processes & Time Series","ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Stationary processes and time series analysis — spectral theory, ARMA models and forecasting."},
    {"slug": "sp_stochproc",    "name": "Foundations – Theory of Stochastic Processes",    "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Theory of stochastic processes — martingales, Markov chains, Brownian motion and stochastic calculus."},
    {"slug": "sp_analysis",     "name": "Foundations – Topics in Analysis",                "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Selected advanced topics in mathematical analysis relevant to statistics and probability."},
    # ── Statistics & Probability (19 ECTS) ───────────────────────────────────
    {"slug": "sp_advprob",      "name": "Statistics & Probability – Advanced Probability", "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Advanced probability theory — measure-theoretic foundations, weak convergence, central limit theorems."},
    {"slug": "sp_bayesian",     "name": "Statistics & Probability – Bayesian Statistics",  "ects": 5,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Bayesian statistics — prior/posterior inference, MCMC methods, hierarchical models and model selection."},
    {"slug": "sp_regression",   "name": "Statistics & Probability – General Regression Models", "ects": 5, "season": "S", "level": 2, "tags": ["technology"],                "description": "General regression models — GLMs, mixed models, generalised additive models and model diagnostics."},
    {"slug": "sp_mathstat",     "name": "Statistics & Probability – Mathematical Statistics","ects": 6, "season": "S",  "level": 2, "tags": ["technology"],                    "description": "Mathematical statistics — estimation theory, hypothesis testing, asymptotic theory and nonparametric methods."},
    {"slug": "sp_multivar",     "name": "Statistics & Probability – Multivariate Statistics","ects": 6, "season": "WS", "level": 2, "tags": ["technology"],                   "description": "Multivariate statistics — PCA, factor analysis, cluster analysis, discriminant analysis and copulas."},
    {"slug": "sp_simulation",   "name": "Statistics & Probability – Statistical Simulation","ects": 3,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Statistical simulation and computer-intensive methods — Monte Carlo, bootstrap, permutation tests."},
    # ── Mathematics in Economics (24 ECTS) ────────────────────────────────────
    {"slug": "sp_or",           "name": "Economics – Applied Operations Research",         "ects": 6,  "season": "S",  "level": 2, "tags": ["technology", "management"],       "description": "Applied operations research — linear programming, integer programming, network optimisation and supply chain models."},
    {"slug": "sp_compeco",      "name": "Economics – Computational Economics",             "ects": 3,  "season": "S",  "level": 2, "tags": ["technology", "management"],       "description": "Computational economics — numerical dynamic programming, agent-based modelling and quantitative macroeconomics."},
    {"slug": "sp_macroeco",     "name": "Economics – Dynamic Macroeconomics",              "ects": 5,  "season": "WS", "level": 2, "tags": ["management"],                    "description": "Dynamic macroeconomics — DSGE models, growth theory, fiscal and monetary policy analysis."},
    {"slug": "sp_gametheory",   "name": "Economics – Game Theory",                         "ects": 5,  "season": "WS", "level": 2, "tags": ["management"],                    "description": "Game theoretic modelling — Nash equilibria, mechanism design, cooperative and evolutionary game theory."},
    {"slug": "sp_microeco",     "name": "Economics – Microeconometrics",                   "ects": 6,  "season": "S",  "level": 2, "tags": ["technology", "management"],       "description": "Microeconometrics — causal inference, panel data, instrumental variables and treatment effect estimation."},
    {"slug": "sp_optctrl",      "name": "Economics – Theory of Optimal Control",           "ects": 3,  "season": "WS", "level": 2, "tags": ["technology", "management"],       "description": "AKANA/AKOR theory of optimal control — Pontryagin's maximum principle, dynamic programming in continuous time."},
    {"slug": "sp_nonlinopt",    "name": "Economics – Nonlinear Optimisation",              "ects": 5,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Nonlinear programming — KKT conditions, convex optimisation, gradient and Newton methods, interior-point algorithms."},
    # ── Subject Specific Electives (20 ECTS) ─────────────────────────────────
    {"slug": "sp_electives",    "name": "Subject Specific Electives",                      "ects": 20, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Elective courses including: data-intensive computing, Econometrics 2, machine learning, stochastic analysis in financial & actuarial mathematics 1 & 2."},
    # ── Data Science Electives (15 ECTS) ─────────────────────────────────────
    {"slug": "sp_ds_electives", "name": "Data Science Electives",                          "ects": 15, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Data science elective pool: advanced database systems, analysis of algorithms, data-intensive computing, deep learning for visual computing, experiment design, information visualisation, machine learning, and theoretical ML foundations."},
]

# ── Technical Mathematics 066 394 modules ────────────────────────────────────
TM394_MODULES = [
    # ── Analysis (24 ECTS, choose specialisations) ────────────────────────────
    {"slug": "tm_fa2",          "name": "Analysis – Functional Analysis 2",                "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Advanced functional analysis — Banach and Hilbert spaces, operators and spectral theory."},
    {"slug": "tm_complex",      "name": "Analysis – Complex Analysis",                     "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Complex analysis — holomorphic functions, Riemann surfaces and complex integration."},
    {"slug": "tm_stochproc",    "name": "Analysis – Theory of Stochastic Processes",       "ects": 8,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Theory of stochastic processes — martingales, Brownian motion, stochastic differential equations."},
    {"slug": "tm_calcvar",      "name": "Analysis – Variational Calculus",                 "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Variational calculus — Euler–Lagrange equations, direct methods, applications in mechanics and optimisation."},
    # ── Discrete Mathematics (24 ECTS, choose specialisations) ───────────────
    {"slug": "tm_algebra2",     "name": "Discrete Maths – Algebra 2",                      "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Advanced algebra — group theory, rings, fields, Galois theory."},
    {"slug": "tm_alganalysis",  "name": "Discrete Maths – Analysis of Algorithms",         "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Asymptotic analysis, combinatorial enumeration, generating functions and probabilistic algorithms."},
    {"slug": "tm_discmethods",  "name": "Discrete Maths – Discrete Methods",               "ects": 6,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "Discrete methods — graph theory, combinatorics, coding theory and discrete optimisation."},
    {"slug": "tm_logic",        "name": "Discrete Maths – Logic & Foundations",            "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Logic and foundations of mathematics — model theory, proof theory, computability."},
    # ── Geometry (24 ECTS, choose specialisations) ────────────────────────────
    {"slug": "tm_geoprocessing","name": "Geometry – Geometry Processing",                  "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Computational geometry processing — mesh algorithms, shape representation and geometric modelling."},
    {"slug": "tm_diffgeo",      "name": "Geometry – Differential Geometry",                "ects": 6,  "season": "S",  "level": 2, "tags": ["technology"],                    "description": "Differential geometry — curves, surfaces, Riemannian manifolds and curvature."},
    {"slug": "tm_geoanalysis",  "name": "Geometry – Geometric Analysis",                   "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Geometric analysis — elliptic PDEs on manifolds, minimal surfaces, geometric flows."},
    {"slug": "tm_topology",     "name": "Geometry – Topology",                             "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Topology — point-set and algebraic topology, fundamental groups, covering spaces, locally compact groups."},
    # ── Modelling & Numerical Simulation (18 ECTS) ────────────────────────────
    {"slug": "tm_pde_model",    "name": "Modelling & Simulation – PDE Modelling",          "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Modelling physical systems with partial differential equations — derivation, analysis and qualitative behaviour."},
    {"slug": "tm_pde_stat",     "name": "Modelling & Simulation – Numerics of PDEs (Stationary)",    "ects": 6, "season": "WS", "level": 2, "tags": ["technology"],           "description": "Numerical methods for stationary PDE problems — finite elements, finite differences, error analysis."},
    {"slug": "tm_pde_instat",   "name": "Modelling & Simulation – Numerics of PDEs (Instationary)",  "ects": 6, "season": "S",  "level": 2, "tags": ["technology"],           "description": "Numerical methods for time-dependent PDE problems — time-stepping schemes, stability and convergence."},
    # ── Bound & Free Electives ────────────────────────────────────────────────
    {"slug": "tm_electives",    "name": "Bound Electives & Transferable Skills",           "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Optional courses from the Technical Mathematics catalogue plus transferable skills. Bridging courses (Algebra 1, Functional Analysis 1, PDEs) available for students needing foundational top-up."},
]

# ── Interdisciplinary Mathematics 066 393 modules ────────────────────────────
IM393_MODULES = [
    # ── Compulsory core modules ───────────────────────────────────────────────
    {"slug": "im_cfd_turb",     "name": "CFD Codes & Turbulent Flows",                     "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Turbulent flow theory and hands-on computation of turbulent flows with CFD codes."},
    {"slug": "im_cfd",          "name": "Computational Fluid Dynamics",                    "ects": 5,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Numerical methods for fluid mechanics — integrated lecture and exercise."},
    {"slug": "im_programming",  "name": "Computer Programming & Parallel Computing",       "ects": 8,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Parallel programming and scientific programming, both tailored to interdisciplinary mathematics applications."},
    {"slug": "im_pde",          "name": "Continuum & Kinetic Modelling with PDEs",         "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Modelling physical systems with partial differential equations — lecture and exercises."},
    {"slug": "im_odes",         "name": "Numerical Methods for ODEs",                      "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "AKNUM numerical methods for ordinary differential equations — lecture and exercises."},
    # ── Elective Module A (choose one) ───────────────────────────────────────
    {"slug": "im_numopt",       "name": "Elective A – Numerical Optimisation",             "ects": 6,  "season": "S",  "level": 2, "tags": ["technology"],                    "description": "AKNUM/AKOR numerical optimisation — theory and exercises."},
    {"slug": "im_iterative",    "name": "Elective A – Iterative Solution of Large Systems","ects": 6,  "season": "S",  "level": 2, "tags": ["technology"],                    "description": "AKNUM iterative solution of large systems of equations — lecture and exercises."},
    {"slug": "im_timeseries",   "name": "Elective A – Stationary Processes & Time Series","ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Stationary processes and time series analysis — lecture and exercises."},
    # ── Elective Module B (choose one) ───────────────────────────────────────
    {"slug": "im_numsim",       "name": "Elective B – Numerical Simulation & Scientific Computing", "ects": 6, "season": "WS", "level": 2, "tags": ["technology"],           "description": "Numerical simulation and scientific computing I."},
    {"slug": "im_multiphys",    "name": "Elective B – Multi-Physics",                      "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Applied fluid mechanics laboratory and finite element methods for multi-physics I."},
    {"slug": "im_hpc",          "name": "Elective B – High Performance Computing",         "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "High performance computing and introduction to Python for interdisciplinary mathematics."},
    # ── Elective Module C (choose one) ───────────────────────────────────────
    {"slug": "im_semiconductor","name": "Elective C – Continuum Models in Semiconductor Theory", "ects": 7, "season": "WS", "level": 2, "tags": ["technology"],              "description": "Introduction to semiconductor physics & devices, and theory/modelling/simulation of MEMS & NEMS."},
    {"slug": "im_stochastic",   "name": "Elective C – Stochastic Analysis",                "ects": 7,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Stochastic analysis in financial and actuarial mathematics 1 — lecture and exercises."},
    # ── Elective Module D (choose one) ───────────────────────────────────────
    {"slug": "im_ml_mfg",       "name": "Elective D – Machine Learning & Intelligent Manufacturing", "ects": 8, "season": "S", "level": 2, "tags": ["technology"],           "description": "Intelligent manufacturing systems and machine learning — applied maths perspective."},
    {"slug": "im_pde_num",      "name": "Elective D – Numerical Methods for PDEs",         "ects": 7,  "season": "S",  "level": 2, "tags": ["technology"],                    "description": "AKNUM numerical methods for partial differential equations — lecture and exercises."},
    # ── Language ─────────────────────────────────────────────────────────────
    {"slug": "im_german",       "name": "German A1",                                       "ects": 3,  "season": "S",  "level": 1, "tags": ["technology"],                    "description": "German language A1/1 — offered to support international students in this English-taught programme."},
]

# ── Chemistry and Materials Technology 066 658 modules ───────────────────────
CMT658_MODULES = [
    # ── Compulsory Subjects (30 ECTS) ─────────────────────────────────────────
    {"slug": "cmt_grundlagen1",  "name": "Foundations I",                                   "ects": 18, "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Phase diagrams, chemicals law & safety, modern characterisation methods, synthesis of inorganic materials, ceramic materials, and chemical technology of metallurgy (TUW/UniW)."},
    {"slug": "cmt_grundlagen2",  "name": "Foundations II & Bridging Module",                "ects": 12, "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Fundamental concepts of materials chemistry, synthesis of organic materials, chemistry & technology of materials seminar, plus inorganic/organic chemical technology bridging and intro to computational chemistry."},
    # ── Group A: Characterisation of Materials ────────────────────────────────
    {"slug": "cmt_wa1",          "name": "WA1 – Thermodynamic Characterisation of Metallic Systems",  "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],          "description": "Thermodynamic characterisation of metallic systems — lecture and practical (UniW)."},
    {"slug": "cmt_wa2",          "name": "WA2 – Characterisation of Solid Materials",       "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Atomistic simulations of materials, surface chemistry & analytics lab, and vibrational spectroscopy (TUW)."},
    {"slug": "cmt_wa3",          "name": "WA3 – Chemistry of Interfaces & Surface Analysis","ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Chemistry & physics of interfaces, kinetics & catalysis, and surface chemistry lab (TUW)."},
    {"slug": "cmt_wa4",          "name": "WA4 – Crystal Structures & Determination",        "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Crystal structures and X-ray structure determination lectures (UniW)."},
    {"slug": "cmt_wa5",          "name": "WA5 – Analytical Aspects of Materials Chemistry", "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Analytical aspects of materials chemistry — two lectures and a practical (UniW)."},
    # ── Group B: Functional & Structural Materials ────────────────────────────
    {"slug": "cmt_wb1",          "name": "WB1 – Energy Storage & Conversion",               "ects": 10, "season": "WS", "level": 2, "tags": ["technology", "sustainability"],  "description": "Electrochemical energy conversion & storage, electrochemical materials & devices, and solid-state electrochemistry (TUW)."},
    {"slug": "cmt_wb2",          "name": "WB2 – Functional Materials",                      "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Functional materials — two lectures and a practical (UniW)."},
    {"slug": "cmt_wb3",          "name": "WB3 – Soft Matter Interfaces",                    "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Soft matter interfaces — practical, exercise, lecture with exercises, and lecture (UniW)."},
    {"slug": "cmt_wb4",          "name": "WB4 – Structural Materials",                      "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Materials selection, materials testing, and materials for mechanical engineering seminar (TUW)."},
    # ── Group C: Material Classes & Synthesis ────────────────────────────────
    {"slug": "cmt_wc1",          "name": "WC1 – Biomaterials",                              "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Biocompatible materials, biomaterials, and biomaterials & biomechanics lab (TUW)."},
    {"slug": "cmt_wc2",          "name": "WC2 – High Performance Materials",                "ects": 10, "season": "WS", "level": 2, "tags": ["technology", "sustainability"],  "description": "Ceramic materials engineering, composites & hybrid materials, powder metallurgy, and HPM lab (TUW)."},
    {"slug": "cmt_wc3",          "name": "WC3 – Nanochemistry",                             "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Chemistry of nanomaterials, technology of nanostructured materials, molecule-based & self-assembled materials, and inorganic chemistry lab (TUW)."},
    {"slug": "cmt_wc4",          "name": "WC4 – Polymer Chemistry",                         "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Special synthetic polymer chemistry, polymer characterisation, and applied macromolecular chemistry lab (TUW)."},
    {"slug": "cmt_wc5",          "name": "WC5 – Colloids & Interfaces",                     "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Colloids and interfaces — lecture and practical (UniW)."},
    {"slug": "cmt_wc6",          "name": "WC6 – Composite Materials",                       "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Composite materials — lecture and practical (UniW)."},
    # ── Group D: Theory & Fundamentals ───────────────────────────────────────
    {"slug": "cmt_wd1",          "name": "WD1 – Estimation of Physicochemical Properties",  "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Estimation of physical-chemical material properties — lecture and practical (UniW)."},
    {"slug": "cmt_wd2",          "name": "WD2 – Structure & Properties of Metallic Systems","ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Structure and properties of metallic systems — two lectures and practical (UniW)."},
    {"slug": "cmt_wd3",          "name": "WD3 – Modelling of Soft Matter & Materials",      "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Modelling of soft matter and materials — lecture, exercise, and practical (UniW)."},
    {"slug": "cmt_wd4",          "name": "WD4 – Digital Methods in Chemistry",              "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Computer science for molecules & materials / digital methods in chemistry — lecture, seminar, and practical (UniW)."},
    {"slug": "cmt_wd5",          "name": "WD5 – Theoretical Materials Chemistry",           "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Physical & theoretical solid-state chemistry, simulation of condensed matter, and theoretical chemistry exercises lab (TUW)."},
    # ── Group E: Materials Mechanics & Processing ─────────────────────────────
    {"slug": "cmt_we1",          "name": "WE1 – Mechanics of Biomaterials",                 "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Computational biomaterials & biomechanics, introduction to biomechanics, and tissue biomechanics lab (TUW)."},
    {"slug": "cmt_we2",          "name": "WE2 – Polymer Technology",                        "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Polymer materials, organic coatings & composites, and polymer technology lab (TUW)."},
    {"slug": "cmt_we3",          "name": "WE3 – Failure Analysis",                          "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Materials characterisation & non-destructive testing, damage analysis, and component failure analysis lab (TUW)."},
    {"slug": "cmt_we4",          "name": "WE4 – Mechanics of Materials",                    "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Multiscale material modelling, computational material modelling, and fracture mechanics (TUW)."},
    {"slug": "cmt_we5",          "name": "WE5 – Processing of Materials",                   "ects": 10, "season": "WS", "level": 2, "tags": ["technology", "sustainability"],  "description": "Plastics processing, additive manufacturing technologies, and materials processing lab & excursion (TUW)."},
]

# ── Green Chemistry 066 652 modules ──────────────────────────────────────────
GC652_MODULES = [
    # ── Grundlagen Green Chemistry (mandatory foundations, 36 ECTS) ──────────
    {"slug": "gc_concepts",     "name": "Concepts of Green Chemistry",                     "ects": 6,  "season": "WS", "level": 1, "tags": ["sustainability", "technology"],  "description": "Green chemistry principles plus recent trends & innovations — joint TUW/BOKU/UniW lecture series."},
    {"slug": "gc_feedstocks",   "name": "Feedstocks & Renewables",                         "ects": 6,  "season": "WS", "level": 1, "tags": ["sustainability"],                "description": "Chemicals from biomass, chemistry & technology of sustainable resources, and biopolymers for sustainable utilisation (BOKU)."},
    {"slug": "gc_envtox",       "name": "Environmental Analytical Chemistry & Toxicology", "ects": 6,  "season": "WS", "level": 1, "tags": ["sustainability", "technology"],  "description": "Principles of toxicology and innovative analytics in green & environmental chemistry (UniW with TUW/BOKU)."},
    {"slug": "gc_sustdev",      "name": "Sustainable Development",                         "ects": 6,  "season": "WS", "level": 1, "tags": ["sustainability"],                "description": "Extraction & recovery of critical materials, and social ecology & technology assessment (TUW/BOKU)."},
    {"slug": "gc_lab",          "name": "Green Chemistry Laboratory",                      "ects": 12, "season": "WS", "level": 1, "tags": ["sustainability", "technology"],  "special": True, "description": "Green Chemistry Lab I & II plus accompanying seminar — intensive joint practical across TUW, BOKU and UniW."},
    # ── Bound Electives (choose one 12 ECTS module, 36 ECTS total) ───────────
    {"slug": "gc_design",       "name": "Elective: Design",                                "ects": 12, "season": "WS", "level": 2, "tags": ["sustainability", "technology"],  "description": "Process design & simulation track: sustainable process evaluation, applied modelling, CFD, computer-aided chemical engineering, data science for green chemistry, and molecular modelling options."},
    {"slug": "gc_synthesis",    "name": "Elective: Synthesis",                             "ects": 12, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Synthesis track: bioorganic chemistry, organometallic chemistry, strategies & methods in organic chemistry, biocatalysis, photochemistry, and advanced organic/inorganic lab courses."},
    {"slug": "gc_reagents",     "name": "Elective: Reagents & Feedstocks",                 "ects": 12, "season": "WS", "level": 2, "tags": ["sustainability", "technology"],  "description": "Feedstock & circular economy track: natural products, biomass utilisation, recycling, urban mining, metabolic engineering, biorefineries, functional nanocellulose, and alternative solvents."},
    {"slug": "gc_processes",    "name": "Elective: Processes & Utilization",               "ects": 12, "season": "WS", "level": 2, "tags": ["sustainability", "technology"],  "description": "Process & energy track: electrochemical energy conversion, biotechnology, fuel cells, bioprocess engineering, membrane technology, thermal biomass utilisation, and porous materials."},
]

# ── Technical Chemistry 066 490 modules ──────────────────────────────────────
TC490_MODULES = [
    # ── Pflichtfächer (mandatory core, 43 ECTS) ──────────────────────────────
    {"slug": "tc_core",         "name": "Core: Theoretical & Industrial Chemistry",        "ects": 6,  "season": "WS", "level": 1, "tags": ["technology", "sustainability"],  "description": "Theoretical chemistry and industrial chemistry — the mandatory foundation shared by all specialisation tracks."},

    # ── Specialisation A: Applied Physical & Analytical Chemistry (37 ECTS) ──
    {"slug": "tc_physchem",     "name": "Physical-Chemical Foundations",                   "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Kinetics & catalysis, and electrochemical energy conversion & storage."},
    {"slug": "tc_surfaces",     "name": "Surfaces & Solids",                               "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Chemistry & physics of interfaces, and physical & theoretical solid-state chemistry."},
    {"slug": "tc_spectro",      "name": "Spectroscopy & Analytical Separation",            "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Vibrational spectroscopy and analytical separation & hyphenated techniques."},
    {"slug": "tc_matanalysis",  "name": "Materials Analysis",                              "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Surface & interface analysis, crystallography & diffraction methods, and analysis of solid materials."},
    {"slug": "tc_physlab",      "name": "Physical & Analytical Chemistry Lab",             "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Hands-on lab: physical chemistry & analytics of surfaces/nanomaterials, and analytical methods & separation techniques."},

    # ── Specialisation B: Applied Synthetic Chemistry (37 ECTS) ──────────────
    {"slug": "tc_molbasics",    "name": "Molecular Basics",                                "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Inorganic molecular chemistry, organic chemistry 3, and physical organic chemistry."},
    {"slug": "tc_matsynthesis", "name": "Synthesis of Materials",                          "ects": 6,  "season": "WS", "level": 1, "tags": ["technology", "sustainability"],  "description": "Synthesis of inorganic and organic materials."},
    {"slug": "tc_analytstrat",  "name": "Analytical Strategies",                           "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Molecular analysis and chemical analysis of materials."},
    {"slug": "tc_synthtech",    "name": "Technological Aspects of Synthesis",              "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Industrial synthesis and kinetics & catalysis applied to synthesis processes."},
    {"slug": "tc_synthlab",     "name": "Advanced Synthesis Lab",                          "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Fortgeschrittenes Synthesepraktikum — intensive advanced laboratory in synthetic chemistry."},

    # ── Specialisation C: Biotechnology & Bioanalytics (37 ECTS) ─────────────
    {"slug": "tc_biochem",      "name": "Biochemistry & Genetic Engineering",              "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Biochemistry II, molecular biology, and methods of gene technology."},
    {"slug": "tc_microbio",     "name": "Biology & Microbiology",                          "ects": 4,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Introduction to biology and microbiology fundamentals for biotechnologists."},
    {"slug": "tc_biotech",      "name": "Biotechnology & Bioprocess Engineering",          "ects": 6,  "season": "WS", "level": 2, "tags": ["technology", "sustainability"],  "description": "Biotechnology 2 and biochemical engineering — industrial bioprocess design and operation."},
    {"slug": "tc_bioanalyt",    "name": "Analytical Biochemistry & Bioinformatics",        "ects": 8,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Instrumental bioanalytics and applied bioinformatics."},
    {"slug": "tc_biolab",       "name": "Biochemistry, Biotechnology & Biology Lab",       "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Integrated laboratory in biochemical engineering, biochemistry, molecular biology and biotechnology."},

    # ── Specialisation D: High-Performance Materials (37 ECTS) ───────────────
    {"slug": "tc_matfund",      "name": "Materials Technology Fundamentals",               "ects": 6,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Physical chemistry of materials and materials science."},
    {"slug": "tc_mattech",      "name": "Materials Technology",                            "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Metallurgy & materials processing, and high-performance ceramics."},
    {"slug": "tc_polymers",     "name": "Polymers & Composites",                           "ects": 6,  "season": "WS", "level": 2, "tags": ["technology", "sustainability"],  "description": "Polymer materials and composites & hybrid materials."},
    {"slug": "tc_matchar",      "name": "Materials Characterisation",                      "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Surface & interface analysis and crystallography using diffraction methods."},
    {"slug": "tc_matlab",       "name": "High-Performance Materials Lab",                  "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Hands-on lab: metals & materials processing, and advanced ceramics & electrochemistry."},

    # ── Specialisation E: Sustainable Technologies & Environmental Eng. (37 ECTS)
    {"slug": "tc_susttech",     "name": "Sustainable Technologies",                        "ects": 9,  "season": "WS", "level": 1, "tags": ["sustainability"],                "description": "Design & assessment of sustainable processes, green chemistry for fine chemicals, and chemical technology of renewable resources."},
    {"slug": "tc_enveng",       "name": "Environmental Engineering",                       "ects": 6,  "season": "WS", "level": 1, "tags": ["sustainability", "technology"],  "description": "Air pollution control techniques and wastewater treatment."},
    {"slug": "tc_envanalyt",    "name": "Environmental & Process Analytics",               "ects": 6,  "season": "WS", "level": 2, "tags": ["sustainability", "technology"],  "description": "Environmental chemistry & analytics and process analytical chemistry."},
    {"slug": "tc_energy",       "name": "Sustainable Energy Technology",                   "ects": 6,  "season": "WS", "level": 2, "tags": ["sustainability", "technology"],  "description": "Electrochemical energy conversion & storage, and fuel & energy technology."},
    {"slug": "tc_envlab",       "name": "Sustainability & Environmental Engineering Lab",  "ects": 10, "season": "WS", "level": 2, "tags": ["sustainability", "technology"],  "special": True, "description": "Lab covering environmental & process analysis, separation technology and energy & fuel technology."},

    # ── Gebundene Wahlfächer (bound electives — cross-track options) ──────────
    {"slug": "tc_electives",    "name": "Bound Electives & Lab Electives",                 "ects": 10, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Cross-track elective modules including bioanalytics, biomicrofluidics, industrial catalysis, mass spectrometry, medicinal chemistry, electrochemistry, electron microscopy, radiochemistry, X-ray structure analysis, polymer chemistry and more, plus corresponding laboratory courses."},
]

# ── Manufacturing and Robotics 066 517 modules ───────────────────────────────
MAR517_MODULES = [
    # ── Technische Grundlagen (core technical foundations, 45 ECTS) ─────────
    {"slug": "mar_addmfg",      "name": "Additive Manufacturing",                          "ects": 9,  "season": "WS", "level": 1, "tags": ["technology", "sustainability"],  "description": "Additive manufacturing technologies, laser processing fundamentals and hands-on materials processing lab."},
    {"slug": "mar_assist",      "name": "Assistance Systems",                              "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Assistance systems for manufacturing 1 & 2 plus human-centred AI — designing intelligent support systems for production workers."},
    {"slug": "mar_robotics",    "name": "Fundamentals of Robotics",                        "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Introduction to robotic systems, mobile robotics and fundamentals of multibody system dynamics."},
    {"slug": "mar_mfgsys",      "name": "Manufacturing Systems",                           "ects": 9,  "season": "WS", "level": 1, "tags": ["technology", "management"],       "description": "Industrial manufacturing systems, machining & forming processes, and maintenance management."},
    {"slug": "mar_materials",   "name": "Materials Engineering",                           "ects": 9,  "season": "WS", "level": 1, "tags": ["technology", "sustainability"],  "description": "Engineering materials, biocompatible materials, and lightweight design with fibre-reinforced polymers."},
    {"slug": "mar_mechatronic", "name": "Mechatronical Systems",                           "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Robot control, automation & drives, and digital control — integrating mechanics, electronics and control engineering."},
    # ── Core specialisation modules ──────────────────────────────────────────
    {"slug": "mar_progsim",     "name": "Programming and Simulation",                      "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "CAD/CAM machining simulation, digital simulation of ergonomics & robotics (DSER), and programming of robotic systems."},
    {"slug": "mar_hri",         "name": "Humans and Robots in Manufacturing",              "ects": 9,  "season": "WS", "level": 2, "tags": ["technology", "management"],       "description": "Assembly planning & design, CobotStudio@Pilotfabrik, knowledge management and robotics in manufacturing."},
    {"slug": "mar_vision",      "name": "Robot Vision",                                    "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Machine vision and robot learning — perception and deep learning for autonomous robotic systems."},
    {"slug": "mar_challenge",   "name": "Robot Challenge",                                 "ects": 9,  "season": "WS", "level": 2, "tags": ["technology"],                    "special": True, "description": "Hands-on capstone: Robot Challenge project, Robo Fetz lab, and industrial engineering seminar."},
    # ── Vertiefung (elective deepening, 15 ECTS) ─────────────────────────────
    {"slug": "mar_vertiefung",  "name": "Specialisation Electives",                        "ects": 15, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Free-choice deepening modules: manipulation & locomotion, robot vision in industry, production information management, industrial data science, systems engineering, VAR, materials selection, and more."},
    # ── Innovation & Entrepreneurship (21 ECTS) ───────────────────────────────
    {"slug": "mar_innov",       "name": "Innovation and Entrepreneurship",                 "ects": 21, "season": "WS", "level": 2, "tags": ["management"],                    "description": "Technology, work & organisation; E&I Garage business model development; innovation theory; project & enterprise financing; virtual product development; leadership, strategy & change management."},
    # ── Free electives ───────────────────────────────────────────────────────
    {"slug": "mar_electives",   "name": "Free Electives & Transferable Skills",            "ects": 9,  "season": "WS", "level": 2, "tags": ["management"],                    "description": "Freie Wahlfächer und Transferable Skills — freely chosen courses and soft-skill development."},
]

# ── Mechanical Engineering 066 445 modules ───────────────────────────────────
ME445_MODULES = [
    # ── Core Advanced Foundations ────────────────────────────────────────────
    {"slug": "me_cfd_turbo",     "name": "CFD for Turbomachinery",                       "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Computational fluid dynamics applied to turbomachinery: rotor-stator interaction, blade design and performance."},
    {"slug": "me_continuum",     "name": "Continuum Mechanics of Solids",                "ects": 5,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Nonlinear continuum mechanics: kinematics, stress measures, constitutive laws and finite deformation."},
    {"slug": "me_strength",      "name": "Strength of Materials",                        "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Advanced strength analysis: failure criteria, fatigue, fracture mechanics and buckling."},
    {"slug": "me_machine_el3",   "name": "Machine Elements 3",                           "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Advanced machine element design: gears, bearings, couplings and seals under complex loading."},
    {"slug": "me_machine_dyn",   "name": "Machine Dynamics",                             "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Vibration analysis, resonance, balancing and dynamic loads in rotating and reciprocating machinery."},
    {"slug": "me_multibody",     "name": "Fundamentals of Multibody System Dynamics",    "ects": 5,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Equations of motion for multibody systems, constraint handling and numerical integration."},
    {"slug": "me_thermo_fluid",  "name": "Fundamentals of Numerical Thermo-Fluid Dynamics","ects": 5,"season": "S",  "level": 1, "tags": ["technology"],                   "description": "Finite volume methods for heat and mass transfer coupled with fluid flow."},
    {"slug": "me_surface_tech",  "name": "Surface Technology",                           "ects": 5,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Surface coatings, tribological treatments and surface engineering for wear and corrosion protection."},
    {"slug": "me_simulation",    "name": "Continuous Simulation",                        "ects": 5,   "season": "S",  "level": 1, "tags": ["technology"],                   "description": "Modelling and simulation of dynamic engineering systems: block diagrams, state-space and co-simulation."},
    {"slug": "me_fluid2",        "name": "Fluid Mechanics 2",                            "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Advanced fluid mechanics: boundary layers, turbulence, compressible flow and internal flows."},
    {"slug": "me_thermodynamics","name": "Thermodynamics in Power Engineering",          "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Thermodynamic cycles for power plants, refrigeration and heat pumps with efficiency analysis."},
    {"slug": "me_virt_prod",     "name": "Virtual Product Development",                  "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "CAD-based product development, digital prototyping and PLM in the engineering design process."},
    {"slug": "me_heat_transfer", "name": "Heat Transfer",                                "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Conduction, convection and radiation: analytical, numerical and experimental methods."},
    {"slug": "me_mat_tech",      "name": "Materials Technology",                         "ects": 5,   "season": "W",  "level": 1, "tags": ["technology"],                   "description": "Engineering materials: steels, light alloys, polymers and composites — selection and processing."},
    # ── Aerodynamics ─────────────────────────────────────────────────────────
    {"slug": "me_gasdynamics",   "name": "Gasdynamics",                                  "ects": 5,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Compressible flow: isentropic relations, shock waves, nozzles and supersonic aerodynamics."},
    {"slug": "me_aerodynamics",  "name": "Aerodynamics",                                 "ects": 5,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Subsonic and transonic aerodynamics: lifting-line theory, panel methods and wing design."},
    {"slug": "me_boundary_layer","name": "Boundary Layer Theory",                        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Laminar and turbulent boundary layers, transition, separation and skin friction."},
    # ── Automotive & Powertrains ─────────────────────────────────────────────
    {"slug": "me_hybrid_drives",  "name": "Hybrid Drives",                               "ects": 3,   "season": "W",  "level": 2, "tags": ["technology", "sustainability"], "description": "Hybrid and electric powertrain architectures, energy management and emissions for road vehicles."},
    {"slug": "me_auto_powertr",  "name": "Automotive Powertrains",                       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Internal combustion engine systems, transmission, drivetrain and vehicle performance analysis."},
    {"slug": "me_auto_eng",      "name": "Automotive Engineering",                       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Vehicle architecture, chassis design, NVH and safety systems in modern passenger cars."},
    {"slug": "me_vehicle_dyn",   "name": "Vehicle System Dynamics",                      "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Longitudinal, lateral and vertical vehicle dynamics, handling, ride comfort and stability control."},
    # ── Biomechanics ─────────────────────────────────────────────────────────
    {"slug": "me_tissue_biom",   "name": "Tissue Biomechanics",                          "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Mechanical behaviour of biological tissues: viscoelasticity, anisotropy and damage mechanics."},
    {"slug": "me_fem_biom",      "name": "Finite Element Methods in Biomechanics",       "ects": 5,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "FEM applied to biomechanical problems: orthopaedic implants, bone remodelling and soft tissue."},
    {"slug": "me_locomotor",     "name": "Modelling of the Human Locomotor System",      "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Musculoskeletal modelling: kinematics, inverse dynamics and neuromuscular control."},
    {"slug": "me_injury_mech",   "name": "Injury Mechanics",                             "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Biomechanics of trauma: injury thresholds, impact protection and accident reconstruction."},
    # ── Composite Structures ─────────────────────────────────────────────────
    {"slug": "me_frp",           "name": "Lightweight Design with Fiber-Reinforced Polymers","ects": 4,"season": "W", "level": 2, "tags": ["technology"],                   "description": "Classical laminate theory, failure criteria and structural design with FRP composites."},
    {"slug": "me_composites_eng","name": "Composites Engineering",                       "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Manufacturing processes, micromechanics and structural analysis of composite material systems."},
    {"slug": "me_sandwich",      "name": "Sandwich Structures",                          "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Analysis and design of sandwich panels: core materials, face sheets and failure modes."},
    # ── Energy Technology ────────────────────────────────────────────────────
    {"slug": "me_hydraulic_mach","name": "Hydraulic Machinery and Systems I",            "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Hydraulic turbines, pumps and fluid power systems: design, characteristic curves and operation."},
    {"slug": "me_thermal_turbo", "name": "Thermal Turbomachines",                        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Gas turbines, steam turbines and compressors: thermodynamic analysis and design principles."},
    {"slug": "me_adv_power_gen", "name": "Advanced Systems for Power Generation",        "ects": 4,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Combined cycle plants, cogeneration and advanced thermodynamic cycles for efficient power generation."},
    {"slug": "me_energy_sys",    "name": "Industrial Energy Systems and Digital Methods","ects": 2,   "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Digital methods for industrial energy system modelling, optimisation and process simulation."},
    # ── Manufacturing & Production ───────────────────────────────────────────
    {"slug": "me_mfg_automation","name": "Manufacturing Automation and Control",         "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "PLC programming, CNC, industrial communication and automation architecture for production."},
    {"slug": "me_machining",     "name": "Machining and Forming",                        "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Metal cutting, chip formation, grinding and metal forming processes and machine tool design."},
    {"slug": "me_mfg_systems",   "name": "Industrial Manufacturing Systems",             "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Flexible manufacturing systems, lean production and production planning and control."},
    {"slug": "me_production_metro","name": "Production Metrology",                       "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Dimensional measurement, CMM operation, uncertainty analysis and quality assurance in production."},
    {"slug": "me_laser_mfg",     "name": "Laser Processing Technology",                  "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Laser cutting, welding, surface treatment and additive manufacturing with laser systems."},
    {"slug": "me_additive_mfg",  "name": "Additive Manufacturing Technologies",          "ects": 2,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "3D printing processes for metals, polymers and ceramics: design for AM and post-processing."},
    # ── FEM & Structural Mechanics ───────────────────────────────────────────
    {"slug": "me_fem_impl",      "name": "Implementation of a Finite Element Program",   "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Programming a finite element code from scratch: weak forms, assembly, solvers and validation."},
    {"slug": "me_adv_fem",       "name": "Advanced Finite Element Methods",              "ects": 5,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "High-order FEM, mixed formulations, contact mechanics and adaptive refinement strategies."},
    {"slug": "me_fem_multiphys", "name": "FEM for Multi-Physics Problems I",             "ects": 4,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Coupled finite element formulations for electromechanical, thermal and piezoelectric problems."},
    {"slug": "me_thin_structures","name": "Structural Mechanics of Plates and Shells",   "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Kirchhoff and Mindlin plate theories, shell elements and buckling of thin-walled structures."},
    # ── Aerospace ────────────────────────────────────────────────────────────
    {"slug": "me_aircraft_des1", "name": "Aircraft Design I",                            "ects": 5,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Conceptual aircraft design: sizing, aerodynamics, propulsion integration and performance estimation."},
    {"slug": "me_aircraft_des2", "name": "Aircraft Design II",                           "ects": 5,   "season": "S",  "level": 3, "tags": ["technology"],                   "description": "Preliminary and detailed aircraft design: structural layout, system architecture and certification."},
    {"slug": "me_aircraft_sys",  "name": "Aircraft Systems Technology",                  "ects": 5,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Avionics, hydraulics, environmental control, fuel and electrical systems in modern aircraft."},
    {"slug": "me_transmissions", "name": "Transmissions for Aviation",                   "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Gearbox design for rotorcraft and turboprop aircraft: load spectra, materials and certification."},
    # ── Dynamics & Control ───────────────────────────────────────────────────
    {"slug": "me_feedback_ctrl", "name": "Feedback Control",                             "ects": 4,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Control system design: PID, root locus, frequency domain methods and robustness analysis."},
    {"slug": "me_digital_ctrl",  "name": "Digital Control",                              "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Discrete-time control systems: Z-transform, digital PID, sampled-data systems and implementation."},
    {"slug": "me_rotordynamics",  "name": "Rotordynamics",                               "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Critical speeds, unbalance response, bearing models and rotordynamic stability analysis."},
    # ── Materials Application ────────────────────────────────────────────────
    {"slug": "me_joining",       "name": "Joining Technology",                           "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Welding, brazing, adhesive bonding and mechanical joining: metallurgy, quality and applications."},
    {"slug": "me_corrosion",     "name": "Corrosion",                                    "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Electrochemical corrosion mechanisms, corrosion protection and lifetime prediction of components."},
    {"slug": "me_damage_anal",   "name": "Damage Analysis",                              "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Failure analysis methods for mechanical components: fractography, root cause and prevention."},
    # ── Product Development & Management ─────────────────────────────────────
    {"slug": "me_ecodesign",     "name": "Product Development, Innovation and ECO-Design","ects": 3,  "season": "S",  "level": 2, "tags": ["technology", "sustainability"], "description": "Systematic product development integrating sustainability, innovation management and ecodesign."},
    {"slug": "me_product_lcm",   "name": "Product Lifecycle Management",                 "ects": 2,   "season": "S",  "level": 2, "tags": ["technology", "management"],     "description": "PLM systems, data management and digital threads across the product lifecycle."},
    {"slug": "me_rehab_tech",    "name": "Rehabilitation Technology",                    "ects": 3,   "season": "S",  "level": 2, "tags": ["technology"],                   "description": "Assistive devices, prostheses, orthotics and functional electrical stimulation for rehabilitation."},
    {"slug": "me_rail_vehicle",  "name": "Rail Vehicle Design",                          "ects": 3,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Structural design, bogie mechanics, carbody dynamics and safety standards for railway vehicles."},
    {"slug": "me_formula_student","name": "Formula Student I&II",                        "ects": 5,   "season": "W",  "level": 2, "tags": ["technology"],                   "description": "Practical engineering design project: build a Formula Student racing car from concept to competition."},
    {"slug": "me_tech_logistics","name": "Technical Logistics",                          "ects": 3,   "season": "W",  "level": 2, "tags": ["technology", "management"],     "description": "Materials handling, transport systems, warehouse design and supply chain engineering."},
]

def seed():
    db = SessionLocal()
    try:
        # ── Skip if already seeded ─────────────────────────────────────────
        if db.query(models.Interest).count() > 0:
            print("Database already seeded. Skipping.")
            return

        # ── Seed interests ─────────────────────────────────────────────────
        interest_map: dict[str, models.Interest] = {}
        for i_data in INTERESTS:
            interest = models.Interest(**i_data)
            db.add(interest)
            db.flush()
            interest_map[interest.key] = interest
        print(f"  ✔ Seeded {len(INTERESTS)} interests")

        # ── Seed Architecture programme ────────────────────────────────────
        arch = models.Program(
            code="066 443",
            name="Architecture",
            description="Innovative design, urban systems, heritage conservation and cutting-edge architectural technologies.",
            ects=120,
            icon="🏛️",
            faculty="Architecture & Planning",
            available=True,
            studio_ects="15,10,5",
            thesis_name="Diploma Thesis",
            thesis_ects=27,
            thesis_description="Independent architectural research and design project.",
            seminar_name="Diploma Seminar & Final Exam",
            seminar_ects=3,
            seminar_description="Thesis supervision seminar + final board examination.",
        )
        db.add(arch)
        db.flush()

        for m_data in ARCH_MODULES:
            tags = m_data.pop("tags", [])
            special = m_data.pop("special", False)
            module = models.Module(
                program_id=arch.id,
                is_special=special,
                **m_data,
            )
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)

        print(f"  ✔ Seeded Architecture (066 443) with {len(ARCH_MODULES)} modules")

        # ── Building Sciences & Environment (066 444) ──────────────────────
        bse = models.Program(
            code="066 444",
            name="Building Sciences and Environment",
            description="Building physics, performance simulation, sustainability, data-driven computing and structural design.",
            ects=120,
            icon="🔬",
            faculty="Architecture & Planning",
            available=True,
            studio_ects="0,0,0",
            thesis_name="Masters Thesis",
            thesis_ects=30,
            thesis_description="Independent research thesis in building sciences or environmental engineering.",
            seminar_name="Master Seminar",
            seminar_ects=2,
            seminar_description="Accompanying research seminar for master thesis students.",
        )
        db.add(bse)
        db.flush()

        for m_data in BSE_MODULES:
            tags = m_data.pop("tags", [])
            special = m_data.pop("special", False)
            module = models.Module(
                program_id=bse.id,
                is_special=special,
                **m_data,
            )
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)

        print(f"  ✔ Seeded Building Sciences & Environment (066 444) with {len(BSE_MODULES)} modules")

        # ── Data Science (066 645) ─────────────────────────────────────────
        ds = models.Program(
            code="066 645",
            name="Data Science",
            description="Machine learning, statistics, big data, visual analytics, semantic technologies and high-performance computing.",
            ects=120,
            icon="📊",
            faculty="Informatics",
            available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis",
            thesis_ects=27,
            thesis_description="Independent research thesis in data science, machine learning or a related domain.",
            seminar_name="Seminar for Master Students & Final Exam",
            seminar_ects=3,
            seminar_description="Thesis supervision seminar for data science master students + final board exam.",
        )
        db.add(ds)
        db.flush()

        for m_data in DS_MODULES:
            tags = m_data.pop("tags", [])
            module = models.Module(program_id=ds.id, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)

        print(f"  ✔ Seeded Data Science (066 645) with {len(DS_MODULES)} modules")

        # ── Business Informatics (066 926) ─────────────────────────────────
        bi = models.Program(
            code="066 926",
            name="Business Informatics",
            description="Data analytics, enterprise engineering, economic modeling, information systems engineering and management science.",
            ects=120,
            icon="💼",
            faculty="Informatics",
            available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis",
            thesis_ects=27,
            thesis_description="Independent research thesis in business informatics or a related specialisation.",
            seminar_name="Seminar for Master Students & Final Exam",
            seminar_ects=3,
            seminar_description="Thesis supervision seminar for business informatics master students + final exam.",
        )
        db.add(bi)
        db.flush()

        for m_data in BI_MODULES:
            tags   = m_data.pop("tags", [])
            special= m_data.pop("special", False)
            module = models.Module(program_id=bi.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)

        print(f"  ✔ Seeded Business Informatics (066 926) with {len(BI_MODULES)} modules")

        # ── Logic and Artificial Intelligence (066 931) ────────────────────
        lai = models.Program(
            code="066 931",
            name="Logic and Artificial Intelligence",
            description="Formal logic, algorithms, symbolic AI, machine learning, trustworthy systems and AI ethics — the theoretical foundations of intelligent systems.",
            ects=120,
            icon="🤖",
            faculty="Informatics",
            available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis",
            thesis_ects=27,
            thesis_description="Independent research thesis in logic, AI, algorithms or a related theoretical area.",
            seminar_name="Seminar for Master Students & Final Exam",
            seminar_ects=3,
            seminar_description="Thesis supervision seminar for Logic and AI master students + final board exam.",
        )
        db.add(lai)
        db.flush()

        for m_data in LAI_MODULES:
            tags    = m_data.pop("tags", [])
            special = m_data.pop("special", False)
            module  = models.Module(program_id=lai.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)

        print(f"  ✔ Seeded Logic and Artificial Intelligence (066 931) with {len(LAI_MODULES)} modules")

        # ── Visual Computing (066 932) ─────────────────────────────────────
        vc = models.Program(
            code="066 932", name="Visual Computing",
            description="Computer graphics, computer vision, visualization, virtual/augmented reality and machine learning for visual applications.",
            ects=120, icon="🎮", faculty="Informatics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in visual computing — graphics, vision, visualization or VR/AR.",
            seminar_name="Seminar for Master Students & Final Exam", seminar_ects=3,
            seminar_description="Thesis supervision seminar for visual computing students + final board exam.",
        )
        db.add(vc); db.flush()
        for m_data in VC_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=vc.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Visual Computing (066 932) with {len(VC_MODULES)} modules")

        # ── Media and Human-Centered Computing (066 935) ───────────────────
        mhcc = models.Program(
            code="066 935", name="Media and Human-Centered Computing",
            description="Human-centred design, HCI, AI, VR/AR, music technology, assistive technologies and wellbeing — where people and technology meet.",
            ects=120, icon="🎭", faculty="Informatics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in media computing, HCI, design or a related human-centred area.",
            seminar_name="Seminar for Master Students & Final Exam", seminar_ects=3,
            seminar_description="Thesis supervision seminar for Media and HCC students + final board exam.",
        )
        db.add(mhcc); db.flush()
        for m_data in MHCC_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=mhcc.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Media and Human-Centered Computing (066 935) with {len(MHCC_MODULES)} modules")

        # ── Medical Informatics (066 936) ──────────────────────────────────
        mi = models.Program(
            code="066 936", name="Medical Informatics",
            description="Medical informatics bridging computer science, medicine and biomedical engineering — from medical imaging to health information systems.",
            ects=120, icon="🏥", faculty="Informatics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in medical informatics, biomedical engineering or digital health.",
            seminar_name="Seminar for Master Students & Final Exam", seminar_ects=3,
            seminar_description="Thesis supervision seminar for medical informatics students + final board exam.",
        )
        db.add(mi); db.flush()
        for m_data in MI_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=mi.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Medical Informatics (066 936) with {len(MI_MODULES)} modules")

        # ── Software Engineering (066 937) ─────────────────────────────────
        se = models.Program(
            code="066 937", name="Software Engineering",
            description="Algorithms, distributed computing, HPC, machine learning, security, software engineering, verification and societal impact of computing.",
            ects=120, icon="⚙️", faculty="Informatics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in software engineering, algorithms, distributed systems or a related area.",
            seminar_name="Seminar for Master Students & Final Exam", seminar_ects=3,
            seminar_description="Thesis supervision seminar for software engineering students + final board exam.",
        )
        db.add(se); db.flush()
        for m_data in SE_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=se.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Software Engineering (066 937) with {len(SE_MODULES)} modules")

        # ── Electrical Power Engineering & Sustainable Energy Systems (066 503)
        ep = models.Program(
            code="066 503", name="Electrical Power Engineering and Sustainable Energy Systems",
            description="Electrical drives, power electronics, smart grids, renewable energy, e-mobility and sustainable energy system modelling.",
            ects=120, icon="⚡", faculty="Electrical Engineering & Information Technology", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in electrical power engineering or sustainable energy systems.",
            seminar_name="Final Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(ep); db.flush()
        for m_data in EPESES_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=ep.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Electrical Power Engineering (066 503) with {len(EPESES_MODULES)} modules")

        # ── Information and Communication Engineering (066 507) ────────────
        ice = models.Program(
            code="066 507", name="Information and Communication Engineering",
            description="Signal processing, wireless/optical communications, machine learning, robotics, smart grids and biomedical engineering.",
            ects=120, icon="📡", faculty="Electrical Engineering & Information Technology", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in communications, signal processing, ML or a related ICE area.",
            seminar_name="Final Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(ice); db.flush()
        for m_data in ICE_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=ice.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Information and Communication Engineering (066 507) with {len(ICE_MODULES)} modules")

        # ── Microelectronics and Photonics (066 508) ───────────────────────
        mep = models.Program(
            code="066 508", name="Microelectronics and Photonics",
            description="Semiconductor technology, photonics, quantum electronics, integrated circuits, MEMS, nanoelectronics and laser systems.",
            ects=120, icon="🔬", faculty="Electrical Engineering & Information Technology", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in microelectronics, photonics, MEMS or a related nanoscale technology.",
            seminar_name="Final Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(mep); db.flush()
        for m_data in MEP_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=mep.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Microelectronics and Photonics (066 508) with {len(MEP_MODULES)} modules")

        # ── Automation and Robotic Systems (066 515) ───────────────────────
        ars = models.Program(
            code="066 515", name="Automation and Robotic Systems",
            description="Industrial automation, mechatronics, robotics, control systems, machine learning for autonomous systems and robot vision.",
            ects=120, icon="🤖", faculty="Electrical Engineering & Information Technology", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in automation, robotics, control systems or related areas.",
            seminar_name="Final Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(ars); db.flush()
        for m_data in ARS_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=ars.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Automation and Robotic Systems (066 515) with {len(ARS_MODULES)} modules")

        # ── International Master Programme Cartography (066 200) ───────────
        cart = models.Program(
            code="066 200", name="International Cartography",
            description="International joint programme in cartography, geoinformation, web mapping and location-based services. Students rotate between TU Wien, TU München, TU Dresden and partner universities.",
            ects=120, icon="🗺️", faculty="Geodesy & Geoinformation", available=True,
            studio_ects="0,0,0",
            thesis_name="Master Thesis", thesis_ects=30,
            thesis_description="Independent cartographic research thesis on a selected topic in geoinformation or cartographic systems.",
            seminar_name="Seminar in Geosciences", seminar_ects=3,
            seminar_description="Research seminar in geoinformation and cartography.",
        )
        db.add(cart); db.flush()
        for m_data in CART_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=cart.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded International Cartography (066 200) with {len(CART_MODULES)} modules (TU Wien semester only)")

        # ── Geodesy and Geoinformation (066 421) ────────────────────────────
        geo = models.Program(
            code="066 421", name="Geodesy and Geoinformation",
            description="Advanced programme covering satellite geodesy, photogrammetry, remote sensing, GIS, cartography, geophysics and engineering geodesy. Trains specialists in spatial data acquisition, processing and analysis.",
            ects=120, icon="🌍", faculty="Geodesy & Geoinformation", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis on a topic in geodesy, geoinformation, cartography or related spatial sciences.",
            seminar_name="Seminar in Geosciences", seminar_ects=3,
            seminar_description="Research seminar in a chosen geoscience specialisation (geodesy, photogrammetry, geoinformation, geophysics).",
        )
        db.add(geo); db.flush()
        for m_data in GEO421_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=geo.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Geodesy and Geoinformation (066 421) with {len(GEO421_MODULES)} modules")


        # ── Materials Sciences (066 434) ───────────────────────────────────
        mat = models.Program(
            code="066 434", name="Materials Sciences",
            description="Interdisciplinary programme at the intersection of physics, chemistry and engineering. Covers quantum mechanics, materials characterisation, computational modelling and a wide range of structural and functional materials including metals, ceramics, polymers, semiconductors and composites.",
            ects=120, icon="⚗️", faculty="Physics & Chemistry", available=True,
            studio_ects="0,0,0",
            thesis_name="Master Thesis", thesis_ects=30,
            thesis_description="Independent research thesis in a chosen area of materials science.",
            seminar_name="Master Thesis Colloquium", seminar_ects=3,
            seminar_description="Colloquium for presentation and discussion of master thesis research.",
        )
        db.add(mat); db.flush()
        for m_data in MAT434_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=mat.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Materials Sciences (066 434) with {len(MAT434_MODULES)} modules")


        # ── Biomedical Engineering (066 453) ───────────────────────────────
        bme = models.Program(
            code="066 453", name="Biomedical Engineering",
            description="Interdisciplinary programme combining engineering, medicine and life sciences. Four specialisation tracks: Biomaterials & Biomechanics, Biomedical Signals & Instrumentation, Mathematical & Computational Biology, and Medical Physics & Imaging.",
            ects=120, icon="🩺", faculty="Electrical Engineering & Information Technology", available=True,
            studio_ects="0,0,0",
            thesis_name="Master Thesis", thesis_ects=30,
            thesis_description="Independent research thesis in a chosen area of biomedical engineering.",
            seminar_name="Project Biomedical Engineering", seminar_ects=6,
            seminar_description="Applied project in the chosen specialisation track.",
        )
        db.add(bme); db.flush()
        for m_data in BME453_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=bme.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Biomedical Engineering (066 453) with {len(BME453_MODULES)} modules")


        # ── Digital Civil Engineering Science (066 522) ─────────────────────
        dce = models.Program(
            code="066 522", name="Digital Civil Engineering Science",
            description="Joint programme between TU Wien and Montanuniversität Leoben bridging civil engineering and computer science. Covers BIM, digital twins, VR/AR, robotics, machine learning and sensor-based monitoring for the digitalisation of construction and infrastructure.",
            ects=120, icon="🏗️", faculty="Civil Engineering", available=True,
            studio_ects="0,0,0",
            thesis_name="Master Thesis", thesis_ects=25,
            thesis_description="Independent research thesis on a topic in digital civil engineering.",
            seminar_name="Thesis Seminar", seminar_ects=3,
            seminar_description="Seminar accompanying the master thesis.",
        )
        db.add(dce); db.flush()
        for m_data in DCE522_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=dce.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Digital Civil Engineering Science (066 522) with {len(DCE522_MODULES)} modules")


        # ── Embedded Computing Systems (066 525) ───────────────────────────
        ecs = models.Program(
            code="066 525", name="Embedded Computing Systems",
            description="Advanced programme covering the full stack from hardware to software in embedded, cyber-physical and autonomous systems. Four extension areas: Circuit Design, Verification & Validation, Devices & ICs, Digital Signal Processing, and Automation & Robotics.",
            ects=120, icon="💾", faculty="Informatics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in a chosen area of embedded computing.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(ecs); db.flush()
        for m_data in ECS525_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=ecs.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Embedded Computing Systems (066 525) with {len(ECS525_MODULES)} modules")


        # ── Quantum Information Science and Technology (066 558) ────────────
        qist = models.Program(
            code="066 558", name="Quantum Information Science and Technology",
            description="Cutting-edge interdisciplinary programme covering quantum physics, quantum hardware, quantum computing and quantum information theory. Bridges physics, computer science and electrical engineering for the quantum technology era.",
            ects=120, icon="⚛️", faculty="Physics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in quantum physics, quantum technology or quantum information.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(qist); db.flush()
        for m_data in QIST558_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=qist.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Quantum Information Science and Technology (066 558) with {len(QIST558_MODULES)} modules")


        # ── Environmental Engineering (066 566) ────────────────────────────
        env = models.Program(
            code="066 566", name="Environmental Engineering",
            description="Interdisciplinary programme addressing environmental challenges through four specialisation tracks: Geodata Acquisition & Processing, Environmental Risk (Air Quality & Climate), Environmental Risk (Water), and Resource Management & Urban Water Engineering.",
            ects=120, icon="🌿", faculty="Civil Engineering", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in a chosen area of environmental engineering.",
            seminar_name="Specialised Practical Training", seminar_ects=5,
            seminar_description="Facheinschlägige Praxis — supervised practical placement in industry or research.",
        )
        db.add(env); db.flush()
        for m_data in ENV566_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=env.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Environmental Engineering (066 566) with {len(ENV566_MODULES)} modules")


        # ── Computational Science and Engineering (066 646) ─────────────────
        cse = models.Program(
            code="066 646", name="Computational Science and Engineering",
            description="Rigorous programme combining advanced numerical methods, HPC and scientific programming with eight application specialisations: Computational Bionics, Building Science, Chemistry & Materials, Electronics, Fluid Dynamics, Informatics, Mathematics, Mechatronics and Solid Mechanics.",
            ects=120, icon="🖥️", faculty="Mathematics & Geoinformation", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in a chosen area of computational science or engineering.",
            seminar_name="Final Board Exam", seminar_ects=1.5,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(cse); db.flush()
        for m_data in CSE646_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=cse.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Computational Science and Engineering (066 646) with {len(CSE646_MODULES)} modules")


        # ── Mechanical Engineering (066 445) ───────────────────────────────
        me = models.Program(
            code="066 445", name="Mechanical Engineering",
            description="Broad and flexible programme covering the full spectrum of mechanical engineering. Advanced foundations in fluid mechanics, thermodynamics, structural mechanics and materials, with 20+ optional specialisation tracks including Aerodynamics, Automotive, Biomechanics, Energy Technology, Manufacturing, Aerospace and more.",
            ects=120, icon="⚙️", faculty="Mechanical and Industrial Engineering", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in a chosen area of mechanical engineering.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(me); db.flush()
        for m_data in ME445_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=me.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Mechanical Engineering (066 445) with {len(ME445_MODULES)} modules")

        # ── Manufacturing and Robotics (066 517) ───────────────────────────
        mar = models.Program(
            code="066 517", name="Manufacturing and Robotics",
            description="Interdisciplinary programme combining advanced manufacturing (additive, machining, materials) with robotics, automation and human-robot collaboration. Features a unique Innovation & Entrepreneurship track and hands-on capstone projects at TU Wien's Pilotfabrik Industrie 4.0.",
            ects=120, icon="🤖", faculty="Mechanical and Industrial Engineering", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in manufacturing technology, robotics or a related engineering domain.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(mar); db.flush()
        for m_data in MAR517_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=mar.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Manufacturing and Robotics (066 517) with {len(MAR517_MODULES)} modules")

        # ── Technical Chemistry (066 490) ──────────────────────────────────
        tc = models.Program(
            code="066 490", name="Technical Chemistry",
            description="Highly flexible programme with a shared chemistry core and five deep specialisation tracks: Applied Physical & Analytical Chemistry, Applied Synthetic Chemistry, Biotechnology & Bioanalytics, High-Performance Materials, and Sustainable Technologies & Environmental Engineering.",
            ects=120, icon="⚗️", faculty="Technical Chemistry", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=30,
            thesis_description="Independent research thesis (Diplomarbeit) accompanied by a track-specific diploma seminar.",
            seminar_name="Diploma Seminar", seminar_ects=1.5,
            seminar_description="DiplomandInnenseminar — accompanying seminar for diploma thesis students.",
        )
        db.add(tc); db.flush()
        for m_data in TC490_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=tc.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Technical Chemistry (066 490) with {len(TC490_MODULES)} modules")

        # ── Green Chemistry (066 652) ───────────────────────────────────────
        gc = models.Program(
            code="066 652", name="Green Chemistry",
            description="Joint TUW/BOKU/UniW programme applying the 12 principles of green chemistry to industrial processes. Shared foundations in sustainable development, environmental toxicology and green lab practice, followed by a choice of four specialisation tracks: Design, Synthesis, Reagents & Feedstocks, or Processes & Utilization.",
            ects=120, icon="🌿", faculty="Technical Chemistry", available=True,
            studio_ects="0,0,0",
            thesis_name="Master Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in green chemistry or a related sustainable technology domain.",
            seminar_name="Commission Final Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(gc); db.flush()
        for m_data in GC652_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=gc.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Green Chemistry (066 652) with {len(GC652_MODULES)} modules")

        # ── Chemistry and Materials Technology (066 658) ───────────────────
        cmt = models.Program(
            code="066 658", name="Chemistry and Materials Technology",
            description="Joint TUW/UniW programme bridging chemistry and materials science. A compulsory core covers inorganic/organic synthesis, ceramics, metallurgy and characterisation methods; students then choose from 20+ elective modules across five groups: Characterisation, Functional & Structural Materials, Material Classes & Synthesis, Theory, and Mechanics & Processing.",
            ects=120, icon="🔬", faculty="Technical Chemistry", available=True,
            studio_ects="0,0,0",
            thesis_name="Master Thesis", thesis_ects=27,
            thesis_description="Independent research thesis in chemistry, materials science or a related domain.",
            seminar_name="Commission Final Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(cmt); db.flush()
        for m_data in CMT658_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=cmt.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Chemistry and Materials Technology (066 658) with {len(CMT658_MODULES)} modules")

        # ── Interdisciplinary Mathematics (066 393) ─────────────────────────
        im = models.Program(
            code="066 393", name="Interdisciplinary Mathematics",
            description="Applied mathematics programme bridging pure numerical methods with engineering and scientific computing. Core covers CFD, parallel programming, PDE modelling and ODE solvers; elective tracks span optimisation, stochastic analysis, semiconductor simulation, high-performance computing, and machine learning for manufacturing.",
            ects=120, icon="📐", faculty="Mathematics & Geoinformation", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in applied or interdisciplinary mathematics.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(im); db.flush()
        for m_data in IM393_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=im.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Interdisciplinary Mathematics (066 393) with {len(IM393_MODULES)} modules")

        # ── Technical Mathematics (066 394) ────────────────────────────────
        tm = models.Program(
            code="066 394", name="Technical Mathematics",
            description="Rigorous pure and applied mathematics programme with four deep subject areas: Analysis (functional analysis, complex analysis, stochastic processes, variational calculus), Discrete Mathematics (algebra, algorithms, logic), Geometry (differential geometry, topology, geometry processing), and Modelling & Numerical Simulation (PDE modelling, stationary and instationary numerics).",
            ects=120, icon="∑", faculty="Mathematics & Geoinformation", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in pure or applied mathematics.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(tm); db.flush()
        for m_data in TM394_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=tm.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Technical Mathematics (066 394) with {len(TM394_MODULES)} modules")

        # ── Statistics – Probability – Mathematics in Economics (066 395) ───
        spme = models.Program(
            code="066 395", name="Statistics – Probability – Mathematics in Economics",
            description="Mathematically rigorous programme at the intersection of statistics, probability theory and quantitative economics. Covers functional analysis, stochastic processes and time series as foundations; deep modules in Bayesian statistics, mathematical statistics, multivariate analysis and general regression; a dedicated economics track with game theory, optimal control and operations research; and flexible data science electives.",
            ects=120, icon="📈", faculty="Mathematics & Geoinformation", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in statistics, probability theory or quantitative economics.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(spme); db.flush()
        for m_data in SPME395_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=spme.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Statistics – Probability – Mathematics in Economics (066 395) with {len(SPME395_MODULES)} modules")

        # ── Financial and Actuarial Mathematics (066 405) ──────────────────
        fam = models.Program(
            code="066 405", name="Financial and Actuarial Mathematics",
            description="Mathematically rigorous programme training specialists for quantitative roles in banking, insurance and risk management. Stochastic analysis and a broad applied-methods foundation lead into a shared core of continuous-time finance, risk management, stochastic control and ruin theory; students then specialise in either the Financial Mathematics stream (credit risk, interest rate models) or the Actuarial Mathematics stream (life insurance, non-life insurance, credibility theory).",
            ects=120, icon="💹", faculty="Mathematics & Geoinformation", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in financial or actuarial mathematics.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(fam); db.flush()
        for m_data in FAM405_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=fam.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Financial and Actuarial Mathematics (066 405) with {len(FAM405_MODULES)} modules")

        # ── Physical Energy and Measurement Engineering (066 460) ──────────
        peme = models.Program(
            code="066 460", name="Physical Energy and Measurement Engineering",
            description="Physics-based programme bridging energy technology and precision measurement. Compulsory foundations in atomic physics, thermodynamics and data analysis lead into two specialist focus areas (Physical Energy Technology and Physical Measurement Technology), extensive free elective catalogues covering nuclear engineering, plasma physics, quantum technologies, spectroscopy, radiation physics and sensors, plus two major supervised research projects.",
            ects=120, icon="⚡", faculty="Physics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in physical energy or measurement engineering.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(peme); db.flush()
        for m_data in PEME460_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=peme.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Physical Energy and Measurement Engineering (066 460) with {len(PEME460_MODULES)} modules")

        # ── Technical Physics (066 461) ─────────────────────────────────────
        tp = models.Program(
            code="066 461", name="Technical Physics",
            description="Comprehensive physics programme combining rigorous theoretical foundations (QM II, electrodynamics, statistical physics, condensed matter) with deep freedom in four elective research catalogues: Theoretical & Mathematical Physics, Atomic & Subatomic Physics, Condensed Matter Physics, and Applied Physics. Two large supervised research projects connect coursework to cutting-edge faculty research groups.",
            ects=120, icon="🔭", faculty="Physics", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in any area of technical or applied physics.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(tp); db.flush()
        for m_data in TP461_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=tp.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Technical Physics (066 461) with {len(TP461_MODULES)} modules")

        # ── Spatial Planning (066 440) ──────────────────────────────────────
        sp = models.Program(
            code="066 440", name="Spatial Planning",
            description="Interdisciplinary programme training spatial planners for urban, regional and rural challenges. Three compulsory subject areas (research methods, planning theory & instruments, planning practice) anchor the degree; students then choose from seven elective specialisation modules covering global city development, rural/alpine planning, city & landscape design, mobility & energy, society & everyday life, real estate & project development, and spatial planning law.",
            ects=120, icon="🗺️", faculty="Architecture and Planning", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in spatial, urban or regional planning.",
            seminar_name="Diploma Seminar", seminar_ects=1.5,
            seminar_description="Diplomseminar — accompanying thesis seminar, offered across several specialisation tracks.",
        )
        db.add(sp); db.flush()
        for m_data in SP440_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=sp.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Spatial Planning (066 440) with {len(SP440_MODULES)} modules")

        # ── Chemical & Process Engineering for Sustainable Production (066 473) ─── ← PDF 35 ✅
        CPE473_MODULES = [
            {"slug": "cpe_tech_basics",    "name": "Technology Assessment & Sustainable Process Development", "ects": 6,  "season": "WS", "level": 1, "tags": ["sustainability", "technology"], "description": "Basics of process development and life cycle assessment; introduction to technology assessment and Sustainable Development Goals."},
            {"slug": "cpe_eng_found",      "name": "Engineering Science Deepening",                          "ects": 9,  "season": "WS", "level": 1, "tags": ["technology"],                    "description": "Stochastics, process control, and heat & mass transfer II — mathematical and thermodynamic foundations for advanced process engineering."},
            {"slug": "cpe_cost_ops",       "name": "Cost Accounting & Operations",                           "ects": 9,  "season": "WS", "level": 1, "tags": ["management", "technology"],      "description": "Cost and performance accounting, safety engineering for chemical engineering, and project management for chemical & process engineering."},
            {"slug": "cpe_apparatus",      "name": "Apparatus & Thermal Plant Engineering",                  "ects": 14, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Pressure vessel technology (lecture + design exercises), equipment for thermal energy I (lecture + exercises), and design and calculation of thermal equipment.", "special": True},
            {"slug": "cpe_materials",      "name": "Materials Technology",                                   "ects": 5,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Material science of non-metallic materials and joining technology."},
            {"slug": "cpe_verfahren",      "name": "Chemical Process Engineering (Core)",                    "ects": 13, "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Thermal, mechanical and chemical process engineering II plus advanced laboratory work — the engineering heart of the programme.", "special": True},
            {"slug": "cpe_chem_tech",      "name": "Chemical Technologies & Analytics",                      "ects": 6,  "season": "WS", "level": 2, "tags": ["technology"],                    "description": "Chemical Technology II, analytical principles & measurement techniques, and process analytical chemistry."},
            {"slug": "cpe_energy_sys",     "name": "Elective: Sustainable Energy Plant Design & Simulation", "ects": 13, "season": "WS", "level": 3, "tags": ["sustainability", "technology"],  "description": "Applied modelling in process & energy engineering, thermal plant equipment II, energy systems lab & seminar, project work in thermal engineering design, thermodynamics in power engineering, industrial plant engineering, and thermodynamics of advanced energy conversion.", "special": True},
            {"slug": "cpe_bioprocess",     "name": "Elective: Bioprocess Engineering & Bioeconomy",         "ects": 13, "season": "WS", "level": 3, "tags": ["sustainability", "technology"],  "description": "Biochemistry I, introduction to biotechnology & bioengineering, food chemistry & technology, bioprocess engineering (lecture + lab), chemical technology of renewable resources, downstream processing, biopharma process technology, and natural products from plants.", "special": True},
            {"slug": "cpe_fuel_energy",    "name": "Elective: Fuel & Energy Technology",                    "ects": 13, "season": "WS", "level": 3, "tags": ["sustainability", "technology"],  "description": "Fuel & energy technology (lecture + seminar + lab), thermal biomass utilisation, refinery technology & fluidised bed systems, combustion reaction engineering, advanced power generation systems, and advanced energy systems seminar.", "special": True},
            {"slug": "cpe_chem_ind",       "name": "Elective: Chemical Technologies & Industrial Production", "ects": 13, "season": "WS", "level": 3, "tags": ["technology"],                   "description": "Powder metallurgy, ceramic materials engineering, hard/superhard materials, petrochemistry, metallurgy, plastics processing, fibre technology, FRP lightweight design, and chemical technology lab.", "special": True},
            {"slug": "cpe_strength",       "name": "Elective: Structural Strength Calculations & Design",   "ects": 13, "season": "WS", "level": 3, "tags": ["technology"],                    "description": "Mechanics III, higher strength of materials, FEM fundamentals, finite elements in application, solid-state continuum mechanics, and pressure equipment model analysis.", "special": True},
            {"slug": "cpe_industrial_e",   "name": "Elective: Industrial Energy Systems & Digital Methods",  "ects": 13, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],  "description": "Energy systems modelling, design & operational optimisation, numerical process simulation of thermal plants, automation for thermal engineering, smart industrial concepts, digital control, state-space MIMO control, and continuous simulation.", "special": True},
            {"slug": "cpe_circular",       "name": "Elective: Circular Economy & Recycling Technologies",   "ects": 13, "season": "WS", "level": 3, "tags": ["sustainability", "management"],  "description": "Thermal waste recovery, recycling processes, resource management (lecture + lab + seminar), waste management excursion, life cycle of materials, circular economy management, urban mining, and mechanical process engineering for circular economy.", "special": True},
            {"slug": "cpe_sustainable_m",  "name": "Elective: Sustainable Materials Selection",             "ects": 13, "season": "WS", "level": 3, "tags": ["sustainability", "technology"],  "description": "Materials testing, materials selection (project + lecture), materials science of steels, polymers for special applications, damage analysis, engineering materials, ecodesign seminar, and project work in eco-design/sustainable product development.", "special": True},
            {"slug": "cpe_systems_proc",   "name": "Elective: Process Systems Engineering",                 "ects": 13, "season": "WS", "level": 3, "tags": ["technology"],                    "description": "Systematic methods in process design, case studies in process design I & II, optimisation in process systems engineering, LCA in process systems engineering, process simulation, membrane technology, and process intensification.", "special": True},
            {"slug": "cpe_fluid_mech",     "name": "Elective: Fluid Mechanics & Numerical Methods",         "ects": 13, "season": "WS", "level": 3, "tags": ["technology"],                    "description": "Numerical thermo-fluid dynamics, numerical methods for fluid mechanics, transport phenomena in biological systems, turbulent flows, numerical methods in engineering I & II, applied fluid mechanics lab, and CFD of separation processes.", "special": True},
            {"slug": "cpe_enviro_tech",    "name": "Elective: Environmental Engineering",                    "ects": 13, "season": "WS", "level": 3, "tags": ["sustainability", "technology"],  "description": "Dust separation, air pollution control, particle measurement technology, environmental chemistry & analytics, emission & ambient air analytics, environmental protection law, wastewater treatment, and environmental chemistry labs.", "special": True},
            {"slug": "cpe_free_elec",      "name": "Free Electives & Transferable Skills",                   "ects": 12, "season": "WS", "level": 3, "tags": ["technology"],                    "description": "Free elective courses from the process engineering catalogue plus transferable skills (language, soft skills, interdisciplinary courses)."},
        ]
        cpe = models.Program(
            code="066 473", name="Chemical and Process Engineering for Sustainable Production",
            description="Highly flexible master's programme combining chemical engineering, process engineering, apparatus design, and sustainability. Students choose one of eight major elective tracks (energy systems, bioprocess engineering, fuel & energy technology, industrial production, structural design, industrial digitalisation, circular economy, or sustainable materials) plus an environmental engineering or fluid mechanics specialisation. Breadth across thermodynamics, fluid mechanics, process simulation, LCA, and circular economy gives graduates impact across energy, chemicals, pharma, and environmental sectors.",
            ects=120, icon="⚗️", faculty="Chemical, Environmental & Bioscience Engineering", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=30,
            thesis_description="Independent research thesis (Diplomarbeit) in any area of chemical and process engineering.",
            seminar_name=None, seminar_ects=0,
            seminar_description=None,
        )
        db.add(cpe); db.flush()
        for m_data in CPE473_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=cpe.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Chemical & Process Engineering for Sustainable Production (066 473) with {len(CPE473_MODULES)} modules")

        # ── Mechanical Engineering – Management (066 482) ─────────────────── ← PDF 36 ✅
        ME482_MODULES = [
            # ── Prüfungsfach: Vertiefende Grundlagen (30 ECTS) — pick any 6 of ~20 modules ──
            {"slug": "wimb_cfd_turbo",    "name": "Computational Fluid Dynamics for Turbomachinery",  "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "CFD fundamentals applied to turbomachinery flows — lecture and exercises."},
            {"slug": "wimb_controlling",  "name": "Controlling, Project & Process Management",        "ects": 5,  "season": "WS", "level": 1, "tags": ["management"],               "description": "Controlling (budgeting, performance measurement) and project & process management fundamentals."},
            {"slug": "wimb_elec2",        "name": "Electrical Engineering & Electronics 2",           "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Advanced electrical engineering and electronics for mechanical and management engineers — lecture and exercises."},
            {"slug": "wimb_continuum",    "name": "Continuum Mechanics of Solids",                    "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Theoretical foundations of solid continuum mechanics — stress, strain, constitutive laws, and large deformations."},
            {"slug": "wimb_fem_basics",   "name": "Finite Element Methods",                           "ects": 5,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Fundamentals of FEM (lecture) plus FEM in engineering applications (VU) — covers linear statics, heat conduction, and structural analysis."},
            {"slug": "wimb_strength",     "name": "Higher Strength of Materials",                     "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Advanced strength of materials covering elastic–plastic behaviour, buckling, and failure criteria."},
            {"slug": "wimb_machine_el",   "name": "Higher Machine Elements",                          "ects": 5,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Machine Elements 3 — advanced design of shafts, bearings, gears, couplings, and seals."},
            {"slug": "wimb_hrm",          "name": "Human Resource Management & Leadership",           "ects": 5,  "season": "S",  "level": 1, "tags": ["management"],               "description": "HRM theories, recruitment, performance appraisal, motivation, and leadership styles — lecture and exercises."},
            {"slug": "wimb_ind_info",     "name": "Industrial Information Systems",                   "ects": 5,  "season": "WS", "level": 1, "tags": ["technology", "management"], "description": "ERP, MES, and digital factory information systems — lecture and exercises."},
            {"slug": "wimb_mach_dyn",     "name": "Machine Dynamics",                                 "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Vibration analysis, balancing, and dynamic behaviour of rotating machinery."},
            {"slug": "wimb_mech3",        "name": "Mechanics 3",                                      "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Analytical and computational mechanics III — rigid body dynamics, vibrations, and stability."},
            {"slug": "wimb_multibody",    "name": "Multibody System Dynamics",                        "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Fundamentals of multibody dynamics: equations of motion, constraints, joints, and simulation."},
            {"slug": "wimb_num_eng",      "name": "Numerical Methods in Engineering",                 "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Numerical Methods in Engineering I & II — ODE/PDE solvers, interpolation, optimisation, and numerical integration."},
            {"slug": "wimb_num_thermo",   "name": "Numerical Thermo-Fluid Dynamics",                  "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "CFD fundamentals for heat transfer and fluid flow — finite volume methods, turbulence modelling, boundary conditions."},
            {"slug": "wimb_surface",      "name": "Surface Technology",                               "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Lecture and lab covering coatings, surface hardening, tribological surface engineering, and quality control."},
            {"slug": "wimb_sim",          "name": "Simulation Technology",                            "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Continuous simulation methods (VU) — modelling dynamic systems, numerical integration, and verification."},
            {"slug": "wimb_fluid2",       "name": "Fluid Mechanics 2",                                "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Advanced fluid mechanics covering compressible flow, boundary layers, and turbulence."},
            {"slug": "wimb_thermo2",      "name": "Thermodynamics 2",                                 "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Thermodynamics in power engineering — power cycles, exergy analysis, and heat exchangers."},
            {"slug": "wimb_appl_thermo",  "name": "Applied Thermodynamics",                           "ects": 5,  "season": "S",  "level": 1, "tags": ["technology"],               "description": "Applied Thermodynamics VU for WIMB — extended cycle analysis, gas dynamics, and refrigeration."},
            {"slug": "wimb_vpd",          "name": "Virtual Product Development",                      "ects": 5,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Virtual Product Development lecture + exercises — CAD-based design, simulation-driven development, and digital twin concepts."},
            {"slug": "wimb_heat_tr",      "name": "Heat Transfer",                                    "ects": 5,  "season": "W",  "level": 1, "tags": ["technology"],               "description": "Heat transfer VU — conduction, convection, radiation, and combined transfer in engineering systems."},
            {"slug": "wimb_mat_tech",     "name": "Materials Technology",                             "ects": 5,  "season": "WS", "level": 1, "tags": ["technology"],               "description": "Materials Science of Steels, Engineering Materials, and Materials Testing 2 — metals, failure modes, and joining."},

            # ── Prüfungsfach: Vertiefung und Projektarbeit (33 ECTS) ──
            {"slug": "wimb_project",      "name": "Project Work",                                     "ects": 5,  "season": "WS", "level": 2, "tags": ["technology", "management"], "description": "Supervised research or engineering project in one of many areas: thermal engineering, lightweight structures, laser processing, vehicle dynamics, biomechanics, logistics, financial controlling, or others.", "special": True},

            # ── Vertiefungsmodule Maschinenbau (choose 2 × 14 ECTS = 28 ECTS) ──
            {"slug": "wimb_aerodyn",      "name": "MB Elective: Aerodynamics",                        "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Asymptotic methods, boundary layer theory, dimensional analysis, gasdynamics, aerodynamics — ideal for aerospace and turbomachinery paths.", "special": True},
            {"slug": "wimb_apparatus",    "name": "MB Elective: Pressure Vessel & Plant Engineering", "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Pressure vessel technology (basics + design work), pressure equipment modelling, and admissibility analysis.", "special": True},
            {"slug": "wimb_auto_ctrl",    "name": "MB Elective: Automation & Control",                "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Digital control, state-space MIMO control, feedback control, advanced automatic control lab, and control seminar.", "special": True},
            {"slug": "wimb_auto_env",     "name": "MB Elective: Automobile, Energy & Environment",   "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],"description": "Hybrid drives, exhaust emissions, automotive powertrains, noise emissions, catalytic pollution reduction, and seminar.", "special": True},
            {"slug": "wimb_biomech_tis",  "name": "MB Elective: Tissue Biomechanics",                 "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Tissue biomechanics (lecture + tutorial + seminar + lab), and FEM in biomechanics.", "special": True},
            {"slug": "wimb_biomech_loc",  "name": "MB Elective: Biomechanics of Locomotor System",   "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Modelling of the human locomotor system, injury mechanics, motor 'muscle' (lecture + lab), and biomechanics seminar.", "special": True},
            {"slug": "wimb_composite",    "name": "MB Elective: Composite Structures",                "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "FRP lightweight design, composite FEM design, seminar, composites engineering, and sandwich structures.", "special": True},
            {"slug": "wimb_energy_asp",   "name": "MB Elective: Energy Technology – Aspects & Applications","ects": 14,"season": "WS","level": 3,"tags": ["technology","sustainability"],"description": "Hydraulic measuring, oil hydraulics, hydraulic machine diagnostics, thermal turbomachinery trends, CFD, pollution control, air conditioning, and refrigeration.", "special": True},
            {"slug": "wimb_energy_adv",   "name": "MB Elective: Advanced Energy Plants",              "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],"description": "Advanced systems for power generation, advanced energy systems seminar, innovative building services, thermodynamics of selected energy technologies.", "special": True},
            {"slug": "wimb_hydraulic",    "name": "MB Elective: Hydraulic Machinery I & II",          "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Hydraulic machinery and hydraulic systems I & II — lecture, exercises, lab, and seminar.", "special": True},
            {"slug": "wimb_turbomach",    "name": "MB Elective: Thermal Turbomachines I & II",        "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Thermal turbomachines (lecture + exercises + lab), CFD for thermal turbomachines, and seminar.", "special": True},
            {"slug": "wimb_thermal_eq",   "name": "MB Elective: Thermal Equipment I & II",            "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],"description": "Thermal equipment 1 & 2, energy systems lab & seminar, design of thermal equipment, and automation for thermal engineering.", "special": True},
            {"slug": "wimb_veh_dyn",      "name": "MB Elective: Vehicle System Dynamics",             "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Vehicle system dynamics, special problems of vehicle dynamics, stability of motion, and vehicle dynamics seminar.", "special": True},
            {"slug": "wimb_mfg_auto",     "name": "MB Elective: Manufacturing Automation",            "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Automation and drives, PLC programming, NC programming, manufacturing systems seminar, robotics in manufacturing, and production planning & control.", "special": True},
            {"slug": "wimb_mfg_metro",    "name": "MB Elective: Production Metrology",                "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Production metrology (lecture + lab), co-ordinate measuring machines, testing of production equipment, and metrology seminar.", "special": True},
            {"slug": "wimb_mfg_sys",      "name": "MB Elective: Manufacturing Systems I & II",        "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Machining and forming, industrial manufacturing systems, machine tool design, industrial robots design, manufacturing seminar, and machining lab.", "special": True},
            {"slug": "wimb_fem_adv",      "name": "MB Elective: Advanced FEM in Engineering Practice","ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "FEM program implementation, advanced FEM, FEM in application, FEM for multi-physics I, modelling & simulation in production technology.", "special": True},
            {"slug": "wimb_conveyors",    "name": "MB Elective: Conveying Technology I & II",         "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Continuous handling equipment, steel structures, lifting/handling lab, bulk material simulation, ropeway systems, and seminar.", "special": True},
            {"slug": "wimb_formula",      "name": "MB Elective: Formula Student I & II",              "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "management"], "description": "Formula Student project work, design competition, teambuilding & leadership, and advanced engineering design & product development.", "special": True},
            {"slug": "wimb_ind_energy",   "name": "MB Elective: Industrial Energy Systems & Digital Methods","ects": 14,"season": "WS","level": 3,"tags": ["technology","sustainability"],"description": "Intro to industrial energy systems, energy systems modelling, design & operational optimisation, numerical simulation of thermal plants, and automation for thermal engineering.", "special": True},
            {"slug": "wimb_powertrains",  "name": "MB Elective: Automotive Powertrains I & II",       "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],"description": "Automotive powertrains (lecture + lab + exercises + seminar), alternative powertrains, fuel cell lab, hydrogen & fuel cells, and thermodynamic propulsion principles.", "special": True},
            {"slug": "wimb_auto_eng",     "name": "MB Elective: Automotive Engineering I & II",       "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Automotive engineering (lecture + lab), automated driving & alternative vehicles, suspension system design, car design seminar, commercial vehicles, and e-mobility storage.", "special": True},
            {"slug": "wimb_laser",        "name": "MB Elective: Laser-Assisted Manufacturing",        "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Laser processing technology, laser technology, precision machining with lasers, laser systems seminar, and lab tutorial.", "special": True},
            {"slug": "wimb_lightweight",  "name": "MB Elective: Lightweight Design I & II",           "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Analytical and numerical methods in lightweight design (lecture + lab), stability problems of elastostatics, light weight structures seminar, and sandwich structures.", "special": True},
            {"slug": "wimb_aviation_gb",  "name": "MB Elective: Aviation Gearboxes",                  "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Transmissions for aviation (lecture + lab + design exercise) and rotorcraft design and its influence on gearbox design.", "special": True},
            {"slug": "wimb_aircraft_d",   "name": "MB Elective: Aircraft Design",                     "ects": 14, "season": "W",  "level": 3, "tags": ["technology"],               "description": "Aircraft Design I & II (VU), and Seminar on Aircraft Design.", "special": True},
            {"slug": "wimb_aircraft_s",   "name": "MB Elective: Aircraft Systems",                    "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Aircraft Systems Technology, Systems Engineering, Flight Lab, and Aeronautical Seminar.", "special": True},
            {"slug": "wimb_mach_trib",    "name": "MB Elective: Machine Elements & Tribology",        "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Machine design lab, tribology of machine elements, lubricated contacts, specific machine design (lecture + exercises), and transmissions selected topics.", "special": True},
            {"slug": "wimb_mechatron",    "name": "MB Elective: Mechatronic Systems",                 "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "FEM for multi-physics I & II, mechatronic systems lab, seminar, electro-active structures, and fluid acoustics.", "special": True},
            {"slug": "wimb_cfd_num",      "name": "MB Elective: Numerical Fluid Mechanics",           "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Numerical methods for fluid mechanics, turbulent flows, CFD-code turbulence calculation, turbulence seminar, and numerical turbulence modelling.", "special": True},
            {"slug": "wimb_ecodesign",    "name": "MB Elective: Product Development & Ecodesign",     "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],"description": "Engineering design & development of new products (lecture + exercises), product development & innovation & eco-design, and ecodesign/sustainable product development seminar.", "special": True},
            {"slug": "wimb_rehab",        "name": "MB Elective: Rehabilitation Technology",           "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Rehabilitation technology, prosthesis, functional electrical stimulation, rehabilitation lab, and seminar.", "special": True},
            {"slug": "wimb_rail",         "name": "MB Elective: Rail Vehicle Design",                 "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Rail vehicle design (lecture + seminar + exercises + lab + design work).", "special": True},
            {"slug": "wimb_student_aero", "name": "MB Elective: Student Aerospace I & II",            "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Student aerospace project, design competition, 3D-CAD methodology, engineering materials, materials diagnostics, additive manufacturing, applied fluid mechanics, and virtual product development.", "special": True},
            {"slug": "wimb_tech_dyn",     "name": "MB Elective: Technical Dynamics",                  "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Rotordynamics (lecture + exercises), computer aided methods for dynamical systems, multibody dynamics special topics, and engineering dynamics lab.", "special": True},
            {"slug": "wimb_logistics_t",  "name": "MB Elective: Technical Logistics",                 "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "management"], "description": "Materials handling & transport technology (lecture + design exercise), technical logistics, and simulation of transport systems.", "special": True},
            {"slug": "wimb_struct_mech",  "name": "MB Elective: Thermo-Electro-Elastic Structural Mechanics","ects": 14,"season": "WS","level": 3,"tags": ["technology"],          "description": "Structural mechanics of rods, plates & shells, computational structural mechanics, thin structures lab, and seminar.", "special": True},
            {"slug": "wimb_mat_app",      "name": "MB Elective: Materials Application",               "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Joining technology, surface technology, corrosion, damage analysis, computer use in materials technology, and atomistic materials modelling.", "special": True},
            {"slug": "wimb_mat_use",      "name": "MB Elective: Materials Use I & II",                "ects": 14, "season": "WS", "level": 3, "tags": ["technology", "sustainability"],"description": "Materials selection, light metals, life cycle of materials, service strength, fracture mechanics, and materials diagnostics.", "special": True},
            {"slug": "wimb_mat_proc",     "name": "MB Elective: Materials Processing",                "ects": 14, "season": "WS", "level": 3, "tags": ["technology"],               "description": "Plastics processing, additive manufacturing technologies, materials processing seminar, biomaterials, biocompatible materials, and excursion.", "special": True},

            # ── Vertiefungsmodule Betriebswissenschaften (choose 2 × 14 ECTS = 28 ECTS) ──
            {"slug": "wimb_entrepreneur", "name": "BW Elective: Entrepreneurship & Innovation",       "ects": 14, "season": "WS", "level": 3, "tags": ["management"],               "description": "Entrepreneurship, E&I Garage (business model development), innovation theory, and entrepreneurship & innovation seminar.", "special": True},
            {"slug": "wimb_fin_mgmt",     "name": "BW Elective: Financial Management",                "ects": 14, "season": "WS", "level": 3, "tags": ["management"],               "description": "Project & enterprise financing, financial management & reporting, advanced financial planning & control, and financial management seminar.", "special": True},
            {"slug": "wimb_ind_eng",      "name": "BW Elective: Industrial Engineering",              "ects": 14, "season": "WS", "level": 3, "tags": ["management", "technology"], "description": "Industrial engineering, assistance systems in manufacturing I, assembly I, Cobot Studio @Pilotfabrik Industry 4.0, industrial engineering seminar.", "special": True},
            {"slug": "wimb_leadership",   "name": "BW Elective: Leadership, Strategy & Change Management","ects": 14,"season": "WS","level": 3,"tags": ["management"],             "description": "Leadership, strategy & change management lecture, leadership VU, strategy VU, change management VU, and leading strategic change seminar.", "special": True},
            {"slug": "wimb_logistics_m",  "name": "BW Elective: Logistics Management",               "ects": 14, "season": "WS", "level": 3, "tags": ["management"],               "description": "Supply chain management, logistics in automotive industry, maintenance & reliability management, PROST production control exercise, and logistics management seminar.", "special": True},
            {"slug": "wimb_people_org",   "name": "BW Elective: Managing People & Organizations",    "ects": 14, "season": "WS", "level": 3, "tags": ["management"],               "description": "Managing people & organizations, organization theory, technology work & organization, and research seminar on organization.", "special": True},
            {"slug": "wimb_pim",          "name": "BW Elective: Production Information Management",  "ects": 14, "season": "WS", "level": 3, "tags": ["management", "technology"], "description": "Knowledge management 4.0, industrial data science, PIM systems, digital simulation of ergonomics & robotics, and smart production systems seminar.", "special": True},
            {"slug": "wimb_risk_mgmt",    "name": "BW Elective: Risk Management",                    "ects": 14, "season": "WS", "level": 3, "tags": ["management"],               "description": "Enterprise risk management fundamentals, risk model management, risk-based performance management, and risk management seminar.", "special": True},

            # ── Fachgebundene Wahl + Allgemeine Bildung ──
            {"slug": "wimb_elec_free",    "name": "Subject-Bound Electives & General Education",     "ects": 27, "season": "WS", "level": 3, "tags": ["technology", "management"], "description": "18 ECTS of subject-bound free electives (biomedical engineering, energy technology seminars, transmissions, advanced materials, production metrology, etc.) plus 9 ECTS general scientific education and transferable skills."},
        ]
        me482 = models.Program(
            code="066 482", name="Mechanical Engineering – Management",
            description="Exceptionally broad master's programme combining rigorous mechanical engineering fundamentals with a full suite of business management specialisations. Students choose 6 modules from ~20 advanced engineering foundations, one supervised project, two of ~30 Maschinenbau deep-dive tracks (aerodynamics, automotive, biomechanics, composites, energy technology, laser manufacturing, lightweight design, aircraft design, rail vehicles, etc.), and two of 8 Betriebswissenschaften tracks (entrepreneurship, financial management, industrial engineering, leadership, logistics, managing people, PIM, risk management). A uniquely dual-competence degree for engineers moving into technical management or entrepreneurship.",
            ects=120, icon="⚙️", faculty="Mechanical and Industrial Engineering", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in any area of mechanical engineering or engineering management.",
            seminar_name="Diploma Seminar", seminar_ects=3,
            seminar_description="Seminar für Diplomanden und Dissertanten — accompanying thesis seminar offered by multiple research groups.",
        )
        db.add(me482); db.flush()
        for m_data in ME482_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=me482.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Mechanical Engineering – Management (066 482) with {len(ME482_MODULES)} modules")

        # ── Civil Engineering Science (066 505) ────────────────────────────── ← PDF 37 ✅
        CES505_MODULES = [
            # ── Interdisciplinary Foundation (10 ECTS, compulsory) ──
            {"slug": "ces_interdiscipl",  "name": "Interdisciplinary Foundation",                      "ects": 10, "season": "WS", "level": 1, "tags": ["technology"],               "description": "Engineering mechanics, planning processes with BIM, and risk assessment in civil engineering — compulsory cross-cutting foundation for all tracks."},

            # ── Track: Structural Engineering – Structures (M1+M2 TW, 28 ECTS) ──
            {"slug": "ces_tw_m1",         "name": "Structural Engineering – Structures (Core)",        "ects": 12, "season": "WS", "level": 1, "tags": ["technology"],               "description": "Structural Concrete 2, Building Construction 2, Timber Construction/Engineering 2, and Steel Constructions 2 — core master-level structural engineering courses."},
            {"slug": "ces_tw_m2",         "name": "Structural Engineering – Structures (Advanced)",    "ects": 16, "season": "WS", "level": 2, "tags": ["technology", "sustainability"],"description": "Advanced concrete engineering, bridge construction, concrete bridges, maintenance & restoration of buildings, building construction 3, steel constructions 3, building materials 2 & 3, and supervised project work.", "special": True},

            # ── Track: Structural Engineering – Theory & Simulation (M1+M2 TS, 28 ECTS) ──
            {"slug": "ces_ts_m1",         "name": "Structural Engineering – Theory & Simulation (Core)","ects": 12, "season": "WS", "level": 1, "tags": ["technology"],              "description": "Structural dynamics, hygrothermal building component assessment, structural analysis-static 2, and finite element methods."},
            {"slug": "ces_ts_m2",         "name": "Structural Engineering – Theory & Simulation (Advanced)","ects": 16,"season": "WS","level": 2,"tags": ["technology"],             "description": "Structural fire protection, building performance evaluation, FEM 2, thin-walled structures theory, mathematics 3 for CE, experimental methods in structural dynamics, numerical methods in structural dynamics, sound insulation & room acoustics, software for structural engineers, and project work.", "special": True},

            # ── Track: Geotechnics (M1+M2 GT, 28 ECTS) ──
            {"slug": "ces_gt_m1",         "name": "Geotechnics (Core)",                               "ects": 12, "season": "W",  "level": 1, "tags": ["technology"],               "description": "Rock engineering & tunneling, ground engineering & soil mechanics 2, soil dynamics, ground exploration & rock classification, applied rock mechanics, geotechnics and natural hazards."},
            {"slug": "ces_gt_m2",         "name": "Geotechnics (Advanced)",                           "ects": 16, "season": "WS", "level": 2, "tags": ["technology"],               "description": "Soil mechanics lab, foundation engineering (incl. grouting), numerical & constitutive geotechnics, geosynthetics, applied rock mechanics exercises & excursion, petrology, FD modelling in geoengineering, engineering geology, underground excavation design, blasting practice, geothermal energy, and project work.", "special": True},

            # ── Track: Construction Process Management (M1+M2 BM, 28 ECTS) ──
            {"slug": "ces_bm_m1",         "name": "Construction Process Management (Core)",            "ects": 12, "season": "WS", "level": 1, "tags": ["management", "technology"], "description": "Construction company management & strategy, planning & execution of construction operations, cost calculation in construction operations, construction economy & project management 2, industrial building, and real estate development."},
            {"slug": "ces_bm_m2",         "name": "Construction Process Management (Advanced)",        "ects": 16, "season": "WS", "level": 2, "tags": ["management", "technology"], "description": "Collaboration in construction, tunnelling construction methods, building construction methods & HVAC basics, site safety & environment, construction contracts & tendering, construction law, labour law, life-cycle costs, integrated BIM design lab, and project work.", "special": True},

            # ── Track: Transport & Mobility (M1+M2 VM, 28 ECTS) ──
            {"slug": "ces_vm_m1",         "name": "Transport & Mobility (Core)",                      "ects": 12, "season": "W",  "level": 1, "tags": ["urban", "technology"],       "description": "Transport & settlement systems, transport carrier & mobility management, railway engineering 2, transport economics, road construction & maintenance, road design & environmental protection."},
            {"slug": "ces_vm_m2",         "name": "Transport & Mobility (Advanced)",                  "ects": 16, "season": "WS", "level": 2, "tags": ["urban", "technology"],       "description": "Environmental hygiene, methods & models in settlement & transport planning, spatial planning, national & European transport policies, railway maintenance, ropeways, railway simulation, public transport, airfields, road pavement materials, pavement design & modelling, road engineering lab, and project work.", "special": True},

            # ── Track: Water & Resources (M1+M2 WR, 28 ECTS) ──
            {"slug": "ces_wr_m1",         "name": "Water & Resources (Core)",                         "ects": 12, "season": "W",  "level": 1, "tags": ["sustainability", "technology"],"description": "Engineering hydrology 2, water management & river basin management, wastewater treatment, resource management, waste management & disposal technology, and hydraulic engineering."},
            {"slug": "ces_wr_m2",         "name": "Water & Resources (Advanced)",                     "ects": 16, "season": "WS", "level": 2, "tags": ["sustainability", "technology"],"description": "Hydraulics 2, dams/reservoirs, hydraulic steel structures, groundwater modelling, water & river basin management exercises, modelling & simulation in water resource systems, hydrometry, drinking water treatment, environmental & economic assessment, thermal waste recovery, landfill & contamination remediation, wastewater lab, and project work.", "special": True},

            # ── Ergänzende Ausbildung (15 ECTS — complementary track modules) ──
            {"slug": "ces_complementary", "name": "Complementary Training",                            "ects": 15, "season": "WS", "level": 2, "tags": ["technology"],               "description": "15 ECTS selected from any of the five track M1+M2 blocks that are not the student's primary and secondary specialisation — ensuring breadth across all civil engineering domains."},

            # ── Free Electives & Transferable Skills ──
            {"slug": "ces_free_elec",     "name": "Free Electives, Transferable Skills & Practice",   "ects": 9,  "season": "WS", "level": 3, "tags": ["technology"],               "description": "9 ECTS from the extensive civil engineering elective catalogue (excursions, seminars, specialist lectures, lab courses) plus transferable skills. Optional specialised practice (Facheinschlägige Praxis) up to 5 ECTS."},
        ]
        ces = models.Program(
            code="066 505", name="Civil Engineering Science",
            description="Comprehensive civil engineering master's programme structured around five specialisation tracks: Structural Engineering – Structures; Structural Engineering – Theory & Simulation; Geotechnics; Construction Process Management; and Transport & Mobility, plus Water & Resources. Students choose a primary track (28 ECTS) and a secondary track (15 ECTS complementary modules), supported by an interdisciplinary BIM/risk/mechanics foundation. The programme combines rigorous analytical methods (FEM, CFD, structural dynamics, geomechanics) with applied project work and a broad elective catalogue spanning railways, hydraulics, materials, and sustainability.",
            ects=120, icon="🏗️", faculty="Civil and Environmental Engineering", available=True,
            studio_ects="0,0,0",
            thesis_name="Diploma Thesis", thesis_ects=27,
            thesis_description="Independent research thesis (Diplomarbeit) in any area of civil engineering.",
            seminar_name="Final Board Exam", seminar_ects=3,
            seminar_description="Kommissionelle Abschlussprüfung — final board examination.",
        )
        db.add(ces); db.flush()
        for m_data in CES505_MODULES:
            tags = m_data.pop("tags", []); special = m_data.pop("special", False)
            module = models.Module(program_id=ces.id, is_special=special, **m_data)
            module.tags = [interest_map[t] for t in tags if t in interest_map]
            db.add(module)
        print(f"  ✔ Seeded Civil Engineering Science (066 505) with {len(CES505_MODULES)} modules")

        # ────────────────────────────────────────────────────────────────────
        # ALL 37 PROGRAMMES SEEDED ✅
        # ────────────────────────────────────────────────────────────────────
        db.commit()
        print("\n✅ Database seeded successfully!")

    except Exception as e:
        db.rollback()
        print(f"❌ Seed failed: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    seed()
