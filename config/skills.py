
"""
ResumeIQ - Central Skills Configuration
========================================

Purpose:
    Maintains a categorized database of technical and professional
    skills used by the ResumeIQ ATS application.

Features:
    1. Comprehensive skill categories.
    2. Canonical skill names.
    3. Skill aliases and synonyms.
    4. Case-insensitive skill normalization.
    5. Duplicate-safe skill retrieval.
    6. Category-based skill lookup.
    7. Extended role-specific skills.

Important:
    Skills are stored using canonical names.
    Aliases map alternative spellings to canonical skill names.
"""

import re


# =============================================================
# 1. CENTRAL SKILL DATABASE
# =============================================================

SKILL_CATEGORIES = {

    "Programming Languages": [
        "Python", "Java", "JavaScript", "TypeScript",
        "C", "C++", "C#", "R", "Go", "Golang",
        "PHP", "Ruby", "Swift", "Kotlin", "Rust",
        "Scala", "Dart", "Perl", "MATLAB",
        "Shell Scripting", "Bash", "PowerShell",
        "SQL", "PL/SQL", "HTML", "CSS"
    ],

    "Python Libraries and Frameworks": [
        "NumPy", "Pandas", "Matplotlib", "Seaborn",
        "Plotly", "SciPy", "Scikit-learn",
        "TensorFlow", "PyTorch", "Keras",
        "OpenCV", "NLTK", "SpaCy",
        "Hugging Face", "Flask", "Django",
        "FastAPI", "Streamlit", "Gradio",
        "BeautifulSoup", "Requests",
        "Pydantic", "PyTest", "Jupyter Notebook"
    ],

    "Data Science and Statistics": [
        "Data Science", "Data Analysis",
        "Exploratory Data Analysis",
        "Statistical Analysis", "Statistics",
        "Probability", "Descriptive Statistics",
        "Inferential Statistics", "Hypothesis Testing",
        "Regression Analysis", "Correlation Analysis",
        "Time Series Analysis", "Feature Engineering",
        "Data Cleaning", "Data Preprocessing",
        "Data Wrangling", "Data Mining",
        "Predictive Analytics", "Prescriptive Analytics",
        "Experimental Design", "A/B Testing",
        "Data Interpretation", "Business Analytics"
    ],

    "Machine Learning and Deep Learning": [
        "Machine Learning", "Supervised Learning",
        "Unsupervised Learning", "Reinforcement Learning",
        "Deep Learning", "Neural Networks",
        "Artificial Neural Networks",
        "Convolutional Neural Networks",
        "Recurrent Neural Networks",
        "CNN", "RNN", "LSTM", "GRU",
        "Decision Trees", "Random Forest",
        "Support Vector Machine",
        "K-Nearest Neighbors",
        "Naive Bayes", "XGBoost",
        "LightGBM", "CatBoost",
        "Gradient Boosting", "Clustering",
        "K-Means Clustering", "Dimensionality Reduction",
        "Principal Component Analysis",
        "Model Training", "Model Evaluation",
        "Model Optimization", "Hyperparameter Tuning",
        "Cross Validation", "Ensemble Learning",
        "Transfer Learning", "Model Deployment"
    ],

    "Artificial Intelligence and Generative AI": [
        "Artificial Intelligence", "Generative AI",
        "Large Language Models", "LLM",
        "Prompt Engineering", "Retrieval Augmented Generation",
        "RAG", "LangChain", "LangGraph",
        "LlamaIndex", "OpenAI API",
        "Hugging Face Transformers",
        "Transformers", "BERT", "GPT",
        "Fine Tuning", "Model Fine-tuning",
        "Vector Database", "Pinecone",
        "ChromaDB", "FAISS",
        "Semantic Search", "AI Agents",
        "Agentic AI", "Embeddings",
        "Sentence Transformers", "Ollama",
        "Multimodal AI", "Responsible AI"
    ],

    "Natural Language Processing": [
        "NLP", "Natural Language Processing",
        "Text Processing", "Text Classification",
        "Sentiment Analysis", "Named Entity Recognition",
        "Information Extraction", "Tokenization",
        "Stemming", "Lemmatization",
        "Text Summarization", "Machine Translation",
        "Language Modeling", "Speech Recognition",
        "Text Generation", "Question Answering",
        "Document Classification"
    ],

    "Web Development": [
        "HTML", "CSS", "JavaScript", "TypeScript",
        "React", "Angular", "Vue.js",
        "Next.js", "Node.js", "Express.js",
        "Django", "Flask", "FastAPI",
        "Bootstrap", "Tailwind CSS",
        "jQuery", "REST API", "GraphQL",
        "Responsive Design", "Web Development",
        "Frontend Development", "Backend Development",
        "Full Stack Development",
        "Web Application Development",
        "Authentication", "JWT",
        "OAuth", "WebSockets"
    ],

    "Databases and Data Storage": [
        "MySQL", "PostgreSQL", "SQLite",
        "Oracle Database", "SQL Server",
        "Microsoft SQL Server", "MongoDB",
        "Redis", "Cassandra", "DynamoDB",
        "Firebase", "Elasticsearch",
        "MariaDB", "Neo4j",
        "Database Design", "Database Management",
        "Database Administration", "Data Modeling",
        "Query Optimization", "Stored Procedures",
        "Database Security", "Data Warehousing",
        "Data Lake", "Data Lakehouse"
    ],

    "Data Engineering and Big Data": [
        "Data Engineering", "ETL",
        "ELT", "Data Pipeline",
        "Apache Spark", "PySpark",
        "Hadoop", "Apache Kafka",
        "Apache Airflow", "Apache Hive",
        "Apache Flink", "Databricks",
        "Snowflake", "Amazon Redshift",
        "Google BigQuery", "dbt",
        "Data Integration", "Data Transformation",
        "Data Orchestration", "Distributed Computing",
        "Big Data", "Data Quality",
        "Data Governance", "Data Warehouse"
    ],

    "Data Visualization and Business Intelligence": [
        "Power BI", "Tableau", "Microsoft Excel",
        "Advanced Excel", "Google Sheets",
        "Looker", "Looker Studio",
        "Qlik Sense", "DAX", "Power Query",
        "Data Visualization", "Dashboard Development",
        "Business Intelligence", "Reporting",
        "KPI Analysis", "Data Storytelling",
        "Financial Modeling", "Pivot Tables"
    ],

    "Cloud Computing": [
        "Cloud Computing", "Amazon Web Services",
        "AWS", "Microsoft Azure", "Azure",
        "Google Cloud Platform", "GCP",
        "Amazon EC2", "Amazon S3",
        "AWS Lambda", "AWS IAM",
        "Azure Functions", "Azure DevOps",
        "Google Compute Engine", "BigQuery",
        "Cloud Storage", "Cloud Architecture",
        "Cloud Security", "Serverless Computing",
        "Cloud Deployment", "Cloud Networking"
    ],

    "DevOps and CI/CD": [
        "DevOps", "CI/CD", "Continuous Integration",
        "Continuous Deployment", "Continuous Delivery",
        "Docker", "Kubernetes",
        "Jenkins", "GitHub Actions",
        "GitLab CI/CD", "Terraform",
        "Ansible", "Prometheus", "Grafana",
        "Linux", "Infrastructure as Code",
        "Configuration Management",
        "Containerization", "Microservices",
        "Monitoring", "Log Management",
        "Infrastructure Automation"
    ],

    "Software Testing and Quality Assurance": [
        "Software Testing", "Manual Testing",
        "Automation Testing", "Selenium",
        "Playwright", "Cypress",
        "Appium", "PyTest", "JUnit",
        "TestNG", "Postman",
        "API Testing", "Performance Testing",
        "Load Testing", "Stress Testing",
        "Regression Testing", "Unit Testing",
        "Integration Testing", "System Testing",
        "Functional Testing", "Test Cases",
        "Test Planning", "Bug Tracking",
        "JIRA", "Quality Assurance",
        "Software Quality"
    ],

    "Cybersecurity and Networking": [
        "Cybersecurity", "Network Security",
        "Information Security", "Ethical Hacking",
        "Penetration Testing", "Vulnerability Assessment",
        "OWASP", "SIEM", "Threat Detection",
        "Incident Response", "Security Monitoring",
        "Firewall", "Cryptography",
        "TCP/IP", "DNS", "HTTP",
        "HTTPS", "Routing", "Switching",
        "Cisco Networking", "Network Administration",
        "Linux Security", "Identity and Access Management"
    ],

    "Software Engineering and Tools": [
        "Data Structures", "Algorithms",
        "Object-Oriented Programming",
        "Functional Programming",
        "System Design", "Design Patterns",
        "Software Development Life Cycle",
        "SDLC", "Agile", "Scrum",
        "Git", "GitHub", "GitLab",
        "Bitbucket", "JIRA",
        "Visual Studio Code", "VS Code",
        "IntelliJ IDEA", "Eclipse",
        "Debugging", "Code Review",
        "Version Control", "Problem Solving",
        "API Development", "Microservices Architecture"
    ],

    "Operating Systems and Systems": [
        "Linux", "Windows", "Unix",
        "Windows Server", "Ubuntu",
        "Operating Systems", "Memory Management",
        "Process Management", "Multithreading",
        "Computer Networks", "System Administration",
        "Shell Scripting", "Bash Scripting"
    ],

    "Mobile App Development": [
        "Android Development", "iOS Development",
        "Android Studio", "Kotlin",
        "Swift", "Flutter", "Dart",
        "React Native", "Firebase",
        "Mobile Application Development",
        "Mobile UI Design", "REST API Integration"
    ],

    "Professional and Soft Skills": [
        "Communication", "Teamwork",
        "Leadership", "Problem Solving",
        "Critical Thinking", "Analytical Thinking",
        "Time Management", "Adaptability",
        "Creativity", "Decision Making",
        "Project Management", "Collaboration",
        "Presentation Skills", "Documentation",
        "Stakeholder Management",
        "Requirements Gathering",
        "Business Analysis", "Research",
        "Attention to Detail", "Conflict Resolution"
    ],

    "Business and Management": [
        "Business Analysis", "Business Strategy",
        "Product Management", "Project Management",
        "Market Research", "Financial Analysis",
        "Risk Management", "Process Improvement",
        "Requirements Analysis", "Business Intelligence",
        "Agile Project Management",
        "Stakeholder Communication",
        "Strategic Planning", "Operations Management"
    ],

    # ---------------------------------------------------------
    # T. ADDITIONAL ROLE-SPECIFIC SKILLS
    # ---------------------------------------------------------

    "Additional Role-Specific Skills": [

        # Data Science, Analytics and Mathematics
        "Product Analytics",
        "Google Analytics",
        "Marketing Analytics",
        "Linear Algebra",
        "Calculus",
        "Research Methodology",
        "Product Strategy",
        "Process Modeling",
        "Planning",

        # Machine Learning and Computer Vision
        "MLOps",
        "Computer Vision",
        "Image Processing",
        "Object Detection",

        # Programming Languages and Development
        "Pointers",
        "STL",
        ".NET",
        "ASP.NET Core",
        "Entity Framework",
        "Concurrency",
        "Spring Boot",
        "Spring Framework",
        "Hibernate",
        "Maven",
        "Software Development",

        # Web and Frontend Development
        "RxJS",
        "Redux",
        "UI Development",

        # Data Engineering and Databases
        "Hive",
        "Informatica",
        "Oracle",
        "NoSQL",
        "Database Performance",
        "Performance Tuning",
        "Backup and Recovery",

        # Cloud Computing
        "EC2",
        "S3",
        "Lambda",
        "IAM",
        "VPC",
        "CloudFormation",
        "Azure Virtual Machines",
        "Azure Storage",
        "Compute Engine",
        "Networking",

        # DevOps and Infrastructure
        "Build Automation",
        "Release Management",
        "Incident Management",
        "Log Analysis",
        "Security",
        "Server Management",
        "Troubleshooting",

        # Testing and Quality Assurance
        "STLC",
        "XPath",
        "Web Testing",
        "JMeter",
        "Test Automation",

        # Cybersecurity
        "Application Security",
        "Secure Coding",
        "Web Application Security",

        # Business and Project Management
        "Sprint Planning",
        "Team Management",

        # Technical Support
        "Technical Support",
        "Hardware Troubleshooting",
        "Software Troubleshooting",
        "Application Support",

        # UI and UX Design
        "UI Design",
        "UX Design",
        "Figma",
        "Wireframing",
        "Prototyping",
        "User Research",
        "Interaction Design",
        "UX Research",
        "Usability Testing"
    ]
}


# =============================================================
# 2. SKILL ALIASES AND SYNONYMS
# =============================================================

SKILL_ALIASES = {

    # Programming
    "py": "Python",
    "js": "JavaScript",
    "ts": "TypeScript",
    "cpp": "C++",
    "c plus plus": "C++",
    "c sharp": "C#",
    "golang": "Go",
    "r programming": "R",
    "pl sql": "PL/SQL",

    # Python ecosystem
    "sklearn": "Scikit-learn",
    "scikit learn": "Scikit-learn",
    "pd": "Pandas",
    "np": "NumPy",
    "tf": "TensorFlow",
    "pytorch": "PyTorch",
    "opencv-python": "OpenCV",
    "cv2": "OpenCV",
    "sklearn library": "Scikit-learn",

    # Data science
    "eda": "Exploratory Data Analysis",
    "exploratory data analysis": "Exploratory Data Analysis",
    "data analytics": "Data Analysis",
    "statistical modeling": "Statistical Analysis",
    "a/b testing": "A/B Testing",

    # Machine learning
    "ml": "Machine Learning",
    "dl": "Deep Learning",
    "ann": "Artificial Neural Networks",
    "artificial neural network": "Artificial Neural Networks",
    "convolutional neural network": "Convolutional Neural Networks",
    "recurrent neural network": "Recurrent Neural Networks",
    "svm": "Support Vector Machine",
    "knn": "K-Nearest Neighbors",
    "pca": "Principal Component Analysis",
    "random forest classifier": "Random Forest",

    # AI and NLP
    "ai": "Artificial Intelligence",
    "gen ai": "Generative AI",
    "genai": "Generative AI",
    "llms": "Large Language Models",
    "llm": "Large Language Models",
    "natural language processing": "Natural Language Processing",
    "nlp": "Natural Language Processing",
    "rag": "Retrieval Augmented Generation",
    "retrieval augmented generation": "Retrieval Augmented Generation",
    "prompt engineering": "Prompt Engineering",
    "sentence-transformers": "Sentence Transformers",
    "huggingface": "Hugging Face",

    # Web development
    "reactjs": "React",
    "react.js": "React",
    "nodejs": "Node.js",
    "node.js": "Node.js",
    "express": "Express.js",
    "expressjs": "Express.js",
    "vue": "Vue.js",
    "nextjs": "Next.js",
    "next.js": "Next.js",
    "restful api": "REST API",
    "rest apis": "REST API",
    "frontend": "Frontend Development",
    "backend": "Backend Development",
    "fullstack": "Full Stack Development",
    "full-stack development": "Full Stack Development",

    # Databases
    "postgres": "PostgreSQL",
    "postgresql database": "PostgreSQL",
    "mongo": "MongoDB",
    "mssql": "Microsoft SQL Server",
    "sql server": "Microsoft SQL Server",
    "amazon dynamodb": "DynamoDB",
    "oracle database": "Oracle Database",

    # Data engineering
    "pyspark": "PySpark",
    "spark": "Apache Spark",
    "kafka": "Apache Kafka",
    "airflow": "Apache Airflow",
    "gcp bigquery": "Google BigQuery",
    "aws redshift": "Amazon Redshift",

    # Visualization
    "ms excel": "Microsoft Excel",
    "excel": "Microsoft Excel",
    "powerbi": "Power BI",
    "power-bi": "Power BI",
    "ms power bi": "Power BI",
    "ms powerbi": "Power BI",

    # Cloud
    "amazon web services": "AWS",
    "amazon aws": "AWS",
    "microsoft azure": "Azure",
    "google cloud": "Google Cloud Platform",
    "gcp": "Google Cloud Platform",

    # DevOps
    "k8s": "Kubernetes",
    "containerization": "Containerization",
    "iac": "Infrastructure as Code",
    "github action": "GitHub Actions",

    # Testing
    "qa": "Quality Assurance",
    "qa testing": "Quality Assurance",
    "api test": "API Testing",
    "automated testing": "Automation Testing",

    # Software engineering
    "oop": "Object-Oriented Programming",
    "object oriented programming": "Object-Oriented Programming",
    "dsa": "Data Structures",
    "data structures and algorithms": "Algorithms",
    "source control": "Version Control",
    "version control system": "Version Control",
    "vscode": "Visual Studio Code",

    # Soft skills
    "problem-solving": "Problem Solving",
    "team work": "Teamwork",
    "time-management": "Time Management",

    # Additional role-specific aliases
    "cisco": "Cisco Networking",
    "ec2": "EC2",
    "amazon ec2": "Amazon EC2",
    "s3": "S3",
    "amazon s3": "Amazon S3",
    "aws lambda": "AWS Lambda",
    "lambda": "Lambda",
    "aws iam": "AWS IAM",
    "iam": "IAM",
    "google compute engine": "Google Compute Engine",
    "compute engine": "Compute Engine",
    "apache hive": "Apache Hive",
    "hive": "Hive",
    "ml ops": "MLOps",
    "machine learning operations": "MLOps",
    "gen ai engineer": "Generative AI",
    "genai engineer": "Generative AI",
    "c sharp dot net": ".NET",
    "dotnet": ".NET",
    "asp net core": "ASP.NET Core",
    "spring": "Spring Framework",
    "oracle db": "Oracle Database",
    "ui ux": "UI/UX Designer"

}


# =============================================================
# 3. BUILD THE COMPLETE SKILL LIST
# =============================================================

def get_all_skills():
    """
    Return every unique canonical skill from all categories.

    Returns:
        list: Alphabetically sorted unique skills.
    """
    all_skills = set()

    for category_skills in SKILL_CATEGORIES.values():
        all_skills.update(category_skills)

    return sorted(all_skills, key=str.casefold)


ALL_SKILLS = get_all_skills()

# Backward-compatible variable name for older project code.
skills = ALL_SKILLS


# =============================================================
# 4. BUILD A CASE-INSENSITIVE LOOKUP
# =============================================================

def _build_skill_lookup():
    """
    Build a case-insensitive mapping of skills and aliases
    to their canonical skill names.
    """
    lookup = {}

    for skill in ALL_SKILLS:
        lookup[skill.casefold()] = skill

    for alias, canonical_name in SKILL_ALIASES.items():
        lookup[alias.casefold()] = canonical_name

    return lookup


SKILL_LOOKUP = _build_skill_lookup()


# =============================================================
# 5. NORMALIZE A SKILL NAME
# =============================================================

def normalize_skill(skill_name):
    """
    Convert a skill or known alias to its canonical name.

    Returns:
        str or None:
            Canonical skill name if recognized.
            None if the input is empty or not recognized.
    """
    if not isinstance(skill_name, str):
        return None

    cleaned_name = re.sub(
        r"\s+",
        " ",
        skill_name.strip()
    )

    if not cleaned_name:
        return None

    return SKILL_LOOKUP.get(cleaned_name.casefold())


# =============================================================
# 6. GET SKILLS BY CATEGORY
# =============================================================

def get_skills_by_category(category):
    """
    Return the skills belonging to a selected category.

    Returns:
        list: Copy of the category skill list.

    Raises:
        ValueError: If the category does not exist.
    """
    if category not in SKILL_CATEGORIES:
        raise ValueError(
            f"Unknown skill category: {category}"
        )

    return SKILL_CATEGORIES[category].copy()


# =============================================================
# 7. GET ALL CATEGORY NAMES
# =============================================================

def get_skill_categories():
    """
    Return all available skill category names.
    """
    return list(SKILL_CATEGORIES.keys())


# =============================================================
# 8. GET TOTAL SKILL COUNT
# =============================================================

def get_skill_count():
    """
    Return the total number of unique canonical skills.
    """
    return len(ALL_SKILLS)


# =============================================================
# 9. NORMALIZE A LIST OF SKILLS
# =============================================================

def normalize_skills(skill_list):
    """
    Normalize a collection of extracted skills.

    Unknown skills are ignored.
    Duplicate canonical skills are removed.

    Returns:
        list: Unique recognized canonical skill names.
    """
    if not isinstance(skill_list, (list, tuple, set)):
        return []

    normalized = []
    seen = set()

    for item in skill_list:
        canonical = normalize_skill(item)

        if canonical is None:
            continue

        key = canonical.casefold()

        if key not in seen:
            normalized.append(canonical)
            seen.add(key)

    return normalized


# =============================================================
# 10. CHECK WHETHER A SKILL IS AVAILABLE
# =============================================================

def is_known_skill(skill_name):
    """
    Check whether a skill or alias exists in the database.

    Returns:
        bool: True if recognized, otherwise False.
    """
    return normalize_skill(skill_name) is not None


# =============================================================
# 11. SEARCH FOR A SKILL
# =============================================================

def search_skills(keyword):
    """
    Search canonical skills by a partial keyword.

    Returns:
        list: Matching canonical skill names.
    """
    if not isinstance(keyword, str) or not keyword.strip():
        return []

    search_term = keyword.strip().casefold()

    return [
        skill for skill in ALL_SKILLS
        if search_term in skill.casefold()
    ]
