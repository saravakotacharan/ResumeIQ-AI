
"""
ResumeIQ - Role-Based Skill Weights
===================================

Purpose:
    Defines the relative importance of skills for all job roles
    configured in job_domains.py.

Weight scale:
    1  = Low importance
    5  = Medium importance
    10 = Very high importance

Important:
    - Existing matching role weights are preserved.
    - Every job role receives a weight configuration.
    - Every required job skill receives a weight.
    - Skill names are normalized to canonical names.
    - Weights are relative values, not percentages.
"""

from config.job_domains import job_domains
from config.skills import normalize_skill


# =============================================================
# 1. EXISTING ROLE-BASED WEIGHTS
# =============================================================

_EXISTING_SKILL_WEIGHTS = {

    "Data Scientist": {
        "Python": 10, "SQL": 8, "Statistics": 9,
        "Machine Learning": 10, "Deep Learning": 7,
        "Pandas": 9, "NumPy": 8, "Scikit-learn": 9,
        "Data Analysis": 9, "Exploratory Data Analysis": 9,
        "Data Visualization": 8, "Matplotlib": 7,
        "Seaborn": 7, "Feature Engineering": 9,
        "Model Evaluation": 9, "TensorFlow": 6,
        "PyTorch": 6, "Power BI": 5, "Tableau": 5
    },

    "Data Analyst": {
        "SQL": 10, "Python": 8, "Microsoft Excel": 9,
        "Power BI": 10, "Tableau": 9, "Data Analysis": 10,
        "Exploratory Data Analysis": 9, "Statistics": 8,
        "Data Cleaning": 9, "Data Visualization": 10,
        "Pandas": 8, "NumPy": 6, "Dashboard Development": 9,
        "Business Intelligence": 9, "KPI Analysis": 8,
        "Communication": 6
    },

    "Business Analyst": {
        "Business Analysis": 10, "Requirements Gathering": 10,
        "SQL": 7, "Microsoft Excel": 9, "Power BI": 8,
        "Tableau": 7, "Data Analysis": 9,
        "Business Intelligence": 8, "Documentation": 9,
        "Communication": 10, "Stakeholder Management": 9,
        "Problem Solving": 8, "Agile": 7, "JIRA": 7
    },

    "BI Developer": {
        "Power BI": 10, "SQL": 10, "DAX": 10,
        "Power Query": 9, "Tableau": 8, "Data Modeling": 9,
        "Data Warehousing": 9, "Microsoft Excel": 7,
        "Business Intelligence": 10, "Dashboard Development": 10,
        "ETL": 8, "Python": 6
    },

    "Machine Learning Engineer": {
        "Python": 10, "Machine Learning": 10,
        "Deep Learning": 9, "Scikit-learn": 9,
        "TensorFlow": 9, "PyTorch": 9, "NumPy": 8,
        "Pandas": 8, "Feature Engineering": 9,
        "Model Training": 9, "Model Evaluation": 9,
        "Model Deployment": 9, "Docker": 7,
        "Kubernetes": 6, "SQL": 7, "Statistics": 8,
        "MLOps": 7
    },

    "AI Engineer": {
        "Python": 10, "Artificial Intelligence": 10,
        "Machine Learning": 9, "Deep Learning": 9,
        "TensorFlow": 8, "PyTorch": 9,
        "Natural Language Processing": 8,
        "Large Language Models": 9, "Generative AI": 9,
        "OpenAI API": 8, "Hugging Face": 8,
        "REST API": 7, "Docker": 6, "SQL": 6
    },

    "NLP Engineer": {
        "Python": 10, "Natural Language Processing": 10,
        "Machine Learning": 9, "Deep Learning": 8,
        "NLTK": 8, "SpaCy": 9, "Hugging Face": 9,
        "Transformers": 9, "BERT": 8, "Text Processing": 9,
        "Tokenization": 8, "Named Entity Recognition": 9,
        "Sentiment Analysis": 8, "PyTorch": 7,
        "TensorFlow": 7
    },

    "Data Engineer": {
        "Python": 9, "SQL": 10, "ETL": 10, "ELT": 9,
        "Apache Spark": 9, "PySpark": 9,
        "Apache Kafka": 8, "Apache Airflow": 9,
        "Hadoop": 7, "Data Pipeline": 10,
        "Data Warehousing": 9, "Snowflake": 8,
        "Amazon Redshift": 8, "Google BigQuery": 8,
        "Databricks": 8, "PostgreSQL": 7,
        "AWS": 7, "Docker": 6
    },

    "Python Developer": {
        "Python": 10, "OOP": 8,
        "Object-Oriented Programming": 9,
        "Data Structures": 8, "Algorithms": 8,
        "SQL": 8, "Django": 8, "Flask": 8,
        "FastAPI": 8, "REST API": 9, "Git": 7,
        "GitHub": 7, "PyTest": 7, "Debugging": 8,
        "Problem Solving": 9
    },

    "Java Developer": {
        "Java": 10, "OOP": 9,
        "Object-Oriented Programming": 9,
        "Data Structures": 8, "Algorithms": 8,
        "Spring Boot": 9, "Hibernate": 8, "SQL": 8,
        "REST API": 8, "Microservices": 8, "Git": 7,
        "Maven": 7, "JUnit": 7, "Problem Solving": 9
    },

    "Software Engineer": {
        "Python": 8, "Java": 8, "C++": 7,
        "Data Structures": 10, "Algorithms": 10,
        "Object-Oriented Programming": 9,
        "System Design": 8, "SQL": 8, "Git": 8,
        "Debugging": 8, "Software Testing": 7,
        "Problem Solving": 10, "Communication": 6
    },

    "Full Stack Developer": {
        "HTML": 9, "CSS": 9, "JavaScript": 10,
        "React": 9, "Node.js": 9, "Express.js": 9,
        "Python": 7, "REST API": 9, "MongoDB": 8,
        "MySQL": 8, "SQL": 8, "Git": 7, "GitHub": 7,
        "Responsive Design": 8, "Authentication": 8,
        "Backend Development": 9, "Frontend Development": 9
    },

    "Frontend Developer": {
        "HTML": 10, "CSS": 10, "JavaScript": 10,
        "TypeScript": 8, "React": 9, "Angular": 8,
        "Vue.js": 8, "Next.js": 8, "Bootstrap": 7,
        "Tailwind CSS": 8, "Responsive Design": 10,
        "Frontend Development": 10, "Git": 7,
        "Web Development": 9
    },

    "Backend Developer": {
        "Python": 9, "Java": 9, "Node.js": 8,
        "Express.js": 8, "Django": 8, "Flask": 7,
        "FastAPI": 8, "SQL": 10, "PostgreSQL": 9,
        "MongoDB": 8, "REST API": 10,
        "Authentication": 8, "Docker": 7,
        "Microservices": 8, "Backend Development": 10
    },

    "React Developer": {
        "JavaScript": 10, "TypeScript": 8,
        "React": 10, "HTML": 9, "CSS": 9,
        "Next.js": 8, "Redux": 7, "REST API": 8,
        "Responsive Design": 9, "Git": 7,
        "Frontend Development": 10
    },

    "Cloud Engineer": {
        "AWS": 10, "Azure": 9,
        "Google Cloud Platform": 8, "Linux": 9,
        "Docker": 9, "Kubernetes": 9, "Terraform": 8,
        "Jenkins": 8, "CI/CD": 9, "Cloud Computing": 10,
        "Cloud Architecture": 9, "Python": 7,
        "Networking": 7, "Cloud Security": 8
    },

    "DevOps Engineer": {
        "Linux": 9, "Docker": 10, "Kubernetes": 10,
        "Jenkins": 9, "Git": 8, "GitHub Actions": 8,
        "Terraform": 9, "Ansible": 8, "CI/CD": 10,
        "AWS": 8, "Azure": 7, "Prometheus": 7,
        "Grafana": 7, "Python": 7, "Bash": 8
    },

    "Database Administrator": {
        "SQL": 10, "MySQL": 9, "PostgreSQL": 9,
        "Oracle Database": 9, "Microsoft SQL Server": 9,
        "Database Administration": 10,
        "Database Design": 9, "Query Optimization": 10,
        "Database Security": 8, "Backup and Recovery": 8,
        "Performance Tuning": 9, "Linux": 7
    },

    "System Administrator": {
        "Linux": 10, "Windows": 9, "Windows Server": 9,
        "Networking": 9, "Bash": 8, "PowerShell": 8,
        "System Administration": 10, "Shell Scripting": 8,
        "Security Monitoring": 7, "Cloud Computing": 7,
        "Troubleshooting": 9
    },

    "QA Engineer": {
        "Software Testing": 10, "Manual Testing": 9,
        "Automation Testing": 9, "Selenium": 10,
        "PyTest": 8, "Postman": 9, "API Testing": 9,
        "Test Cases": 9, "Regression Testing": 8,
        "JIRA": 8, "Bug Tracking": 9,
        "Quality Assurance": 10
    },

    "Cybersecurity Analyst": {
        "Cybersecurity": 10, "Network Security": 9,
        "Information Security": 10, "SIEM": 9,
        "Threat Detection": 9, "Incident Response": 9,
        "Vulnerability Assessment": 9,
        "Penetration Testing": 8, "Linux": 8,
        "Networking": 8, "Cryptography": 7,
        "Security Monitoring": 9
    },

    "Project Manager": {
        "Project Management": 10, "Agile": 9,
        "Scrum": 9, "Communication": 10,
        "Leadership": 10, "Teamwork": 9,
        "Risk Management": 9, "Time Management": 9,
        "JIRA": 8, "Stakeholder Management": 10,
        "Documentation": 8, "Problem Solving": 8
    },

    "Product Manager": {
        "Product Management": 10, "Business Analysis": 9,
        "Market Research": 9, "Product Strategy": 9,
        "Communication": 10, "Leadership": 8,
        "Data Analysis": 8, "Agile": 8, "Scrum": 7,
        "Stakeholder Management": 9,
        "Requirements Gathering": 9
    }
}


# =============================================================
# 2. ROLE NAME MIGRATION
# =============================================================

_ROLE_NAME_MIGRATIONS = {
    "GenAI Engineer": "Generative AI Engineer",
    "Automation Test Engineer": "Automation Tester"
}


# =============================================================
# 3. PRIORITY SKILLS FOR ADDITIONAL ROLES
# =============================================================

_ROLE_PRIORITY_SKILLS = {

    "Junior Data Scientist": [
        "Python", "Statistics", "Machine Learning",
        "Pandas", "Scikit-learn"
    ],
    "Business Data Analyst": [
        "SQL", "Power BI", "Data Analysis",
        "Business Analysis", "Requirements Gathering"
    ],
    "Product Analyst": [
        "SQL", "Product Analytics", "A/B Testing",
        "Data Analysis", "Statistics"
    ],
    "Marketing Data Analyst": [
        "Google Analytics", "Marketing Analytics",
        "SQL", "Data Analysis"
    ],
    "Financial Data Analyst": [
        "Financial Analysis", "Microsoft Excel",
        "SQL", "Statistics"
    ],
    "Quantitative Analyst": [
        "Python", "Statistics", "Probability",
        "Linear Algebra", "Calculus"
    ],
    "Junior Machine Learning Engineer": [
        "Python", "Machine Learning", "Scikit-learn",
        "Statistics", "Model Evaluation"
    ],
    "Deep Learning Engineer": [
        "Python", "Deep Learning", "Neural Networks",
        "TensorFlow", "PyTorch"
    ],
    "Computer Vision Engineer": [
        "Python", "Computer Vision", "OpenCV",
        "Deep Learning", "Object Detection"
    ],
    "LLM Engineer": [
        "Python", "Large Language Models",
        "Generative AI", "Transformers",
        "Prompt Engineering", "RAG"
    ],
    "AI Research Engineer": [
        "Python", "Artificial Intelligence",
        "Machine Learning", "Deep Learning",
        "Linear Algebra", "Research Methodology"
    ],
    "Junior Software Developer": [
        "Python", "Java", "Data Structures",
        "Algorithms", "Problem Solving"
    ],
    "C Developer": [
        "C", "Pointers", "Memory Management",
        "Data Structures", "Debugging"
    ],
    "C++ Developer": [
        "C++", "Object-Oriented Programming",
        "STL", "Data Structures", "Algorithms"
    ],
    "C# Developer": [
        "C#", ".NET", "ASP.NET Core",
        "Entity Framework", "SQL Server"
    ],
    "Go Developer": [
        "Go", "Concurrency", "Microservices",
        "REST API", "Docker"
    ],
    "Software Development Engineer": [
        "Data Structures", "Algorithms",
        "Problem Solving", "System Design",
        "Object-Oriented Programming"
    ],
    "Backend Web Developer": [
        "Node.js", "REST API", "SQL",
        "Express.js", "Authentication"
    ],
    "Angular Developer": [
        "Angular", "TypeScript", "RxJS",
        "JavaScript", "HTML"
    ],
    "Node.js Developer": [
        "Node.js", "JavaScript", "Express.js",
        "REST API", "Authentication"
    ],
    "Junior Data Engineer": [
        "Python", "SQL", "ETL",
        "Data Pipeline", "Data Warehouse"
    ],
    "Big Data Engineer": [
        "Apache Spark", "Hadoop", "Kafka",
        "Hive", "Distributed Computing"
    ],
    "ETL Developer": [
        "SQL", "ETL", "Informatica",
        "Data Pipeline", "Data Integration"
    ],
    "Analytics Engineer": [
        "SQL", "dbt", "Data Modeling",
        "Data Transformation", "Data Warehouse"
    ],
    "Data Warehouse Developer": [
        "SQL", "Data Warehouse", "Data Modeling",
        "ETL", "Database Design"
    ],
    "AWS Cloud Engineer": [
        "AWS", "EC2", "S3", "IAM",
        "Lambda", "VPC", "CloudFormation"
    ],
    "Azure Cloud Engineer": [
        "Azure", "Azure Virtual Machines",
        "Azure Storage", "Azure Functions",
        "Azure DevOps"
    ],
    "Google Cloud Engineer": [
        "Google Cloud Platform", "Compute Engine",
        "Cloud Storage", "BigQuery", "Kubernetes"
    ],
    "Cloud Architect": [
        "Cloud Architecture", "AWS", "Azure",
        "Google Cloud Platform", "Security",
        "Networking"
    ],
    "Junior DevOps Engineer": [
        "Linux", "Git", "Docker", "CI/CD", "Jenkins"
    ],
    "Site Reliability Engineer": [
        "Linux", "Kubernetes", "Monitoring",
        "Prometheus", "Grafana", "Incident Management"
    ],
    "Platform Engineer": [
        "Kubernetes", "Docker", "Terraform",
        "Cloud Computing", "Infrastructure Automation"
    ],
    "Build and Release Engineer": [
        "CI/CD", "Jenkins", "Build Automation",
        "Release Management", "Git"
    ],
    "SQL Developer": [
        "SQL", "Database Design", "Stored Procedures",
        "Query Optimization", "PostgreSQL"
    ],
    "Database Developer": [
        "SQL", "Database Design", "Stored Procedures",
        "Query Optimization", "Data Modeling"
    ],
    "NoSQL Database Engineer": [
        "MongoDB", "Redis", "Cassandra",
        "NoSQL", "Database Performance"
    ],
    "Power BI Developer": [
        "Power BI", "DAX", "Power Query",
        "SQL", "Dashboard Development"
    ],
    "Tableau Developer": [
        "Tableau", "SQL", "Data Visualization",
        "Dashboard Development", "Data Modeling"
    ],
    "BI Analyst": [
        "SQL", "Power BI", "Tableau",
        "Data Analysis", "Business Intelligence"
    ],
    "Software Test Engineer": [
        "Software Testing", "Manual Testing",
        "Automation Testing", "Test Cases", "Selenium"
    ],
    "Automation Tester": [
        "Automation Testing", "Selenium",
        "Python", "Java", "API Testing"
    ],
    "Selenium Tester": [
        "Selenium", "Automation Testing",
        "XPath", "Java", "Python"
    ],
    "Software Development Engineer in Test": [
        "Automation Testing", "Python", "Java",
        "Selenium", "API Testing", "CI/CD"
    ],
    "Performance Test Engineer": [
        "Performance Testing", "JMeter",
        "Load Testing", "Stress Testing", "Monitoring"
    ],
    "Security Analyst": [
        "Cybersecurity", "SIEM", "Threat Detection",
        "Incident Response", "Vulnerability Assessment"
    ],
    "SOC Analyst": [
        "SIEM", "Log Analysis", "Threat Detection",
        "Incident Response", "Security Monitoring"
    ],
    "Penetration Tester": [
        "Penetration Testing", "Ethical Hacking",
        "Web Application Security", "OWASP",
        "Vulnerability Assessment"
    ],
    "Application Security Engineer": [
        "Application Security", "Secure Coding",
        "OWASP", "Penetration Testing",
        "Vulnerability Assessment"
    ],
    "Network Engineer": [
        "Networking", "TCP/IP", "Cisco",
        "Routing", "Switching"
    ],
    "Linux System Administrator": [
        "Linux", "Bash", "Shell Scripting",
        "System Administration", "Server Management"
    ],
    "IT Business Analyst": [
        "Business Analysis", "Requirements Gathering",
        "Process Modeling", "Documentation", "Agile"
    ],
    "Scrum Master": [
        "Scrum", "Agile", "Sprint Planning",
        "Team Management", "Communication"
    ],
    "Technical Support Engineer": [
        "Troubleshooting", "Technical Support",
        "Networking", "Problem Solving"
    ],
    "IT Support Engineer": [
        "Windows", "Networking",
        "Hardware Troubleshooting",
        "Software Troubleshooting"
    ],
    "Application Support Engineer": [
        "Application Support", "SQL",
        "Troubleshooting", "Log Analysis",
        "Incident Management"
    ],
    "UI Developer": [
        "HTML", "CSS", "JavaScript",
        "UI Development", "Responsive Design"
    ],
    "UI/UX Designer": [
        "UI Design", "UX Design", "Figma",
        "Wireframing", "Prototyping", "User Research"
    ],
    "UX Researcher": [
        "UX Research", "User Research",
        "Usability Testing", "Research Methodology",
        "Data Analysis"
    ]
}


# =============================================================
# 4. SECONDARY PRIORITY SKILLS
# =============================================================

_ROLE_SECONDARY_SKILLS = {

    "Junior Data Scientist": [
        "SQL", "NumPy", "Data Analysis",
        "Data Visualization", "Exploratory Data Analysis"
    ],
    "Business Data Analyst": [
        "Microsoft Excel", "Statistics",
        "Data Visualization", "Communication"
    ],
    "Product Analyst": [
        "Python", "Microsoft Excel",
        "Data Visualization", "Communication"
    ],
    "Marketing Data Analyst": [
        "Python", "Microsoft Excel",
        "Data Visualization", "Power BI"
    ],
    "Financial Data Analyst": [
        "Python", "Data Analysis",
        "Data Visualization", "Power BI"
    ],
    "Quantitative Analyst": [
        "R", "Financial Modeling",
        "Machine Learning", "Time Series Analysis"
    ],
    "Junior Machine Learning Engineer": [
        "Pandas", "NumPy", "Deep Learning"
    ],
    "Deep Learning Engineer": [
        "CNN", "RNN", "Computer Vision", "NLP"
    ],
    "Computer Vision Engineer": [
        "TensorFlow", "PyTorch", "Image Processing", "CNN"
    ],
    "LLM Engineer": [
        "LangChain", "Vector Database",
        "Model Fine-tuning", "Embeddings"
    ],
    "AI Research Engineer": [
        "Statistics", "PyTorch", "TensorFlow"
    ],
    "Junior Software Developer": [
        "C", "SQL", "Git", "Object-Oriented Programming"
    ],
    "C Developer": [
        "Operating Systems", "Algorithms", "Problem Solving"
    ],
    "C++ Developer": [
        "Memory Management", "Multithreading", "Git"
    ],
    "C# Developer": [
        "Object-Oriented Programming", "REST API", "Git"
    ],
    "Go Developer": [
        "SQL", "Git"
    ],
    "Software Development Engineer": [
        "Python", "Java", "C++",
        "Object-Oriented Programming", "SQL", "Git"
    ],
    "Backend Web Developer": [
        "Python", "JavaScript", "Django",
        "Flask", "FastAPI", "MongoDB"
    ],
    "Angular Developer": [
        "HTML", "CSS", "REST API", "Git"
    ],
    "Node.js Developer": [
        "MongoDB", "SQL", "Git"
    ],
    "Junior Data Engineer": [
        "Pandas", "Apache Spark", "Git"
    ],
    "Big Data Engineer": [
        "Python", "Java", "SQL", "Data Pipeline"
    ],
    "ETL Developer": [
        "Python", "Data Warehouse", "Apache Airflow", "SQL"
    ],
    "Analytics Engineer": [
        "Python", "Git", "Snowflake", "Data Quality"
    ],
    "Data Warehouse Developer": [
        "Snowflake", "Amazon Redshift", "Oracle", "ETL"
    ],
    "AWS Cloud Engineer": [
        "Docker", "Linux", "Networking"
    ],
    "Azure Cloud Engineer": [
        "Linux", "Docker", "Networking"
    ],
    "Google Cloud Engineer": [
        "Docker", "Networking", "Kubernetes"
    ],
    "Cloud Architect": [
        "Microservices", "Kubernetes", "Terraform"
    ],
    "Junior DevOps Engineer": [
        "Python", "AWS", "Shell Scripting"
    ],
    "Site Reliability Engineer": [
        "Python", "Docker", "Cloud Computing"
    ],
    "Platform Engineer": [
        "Linux", "Python", "CI/CD"
    ],
    "Build and Release Engineer": [
        "Linux", "Docker", "Python"
    ],
    "SQL Developer": [
        "MySQL", "Oracle", "SQL Server"
    ],
    "Database Developer": [
        "MySQL", "PostgreSQL", "Oracle"
    ],
    "NoSQL Database Engineer": [
        "Python", "Data Modeling", "Database Design"
    ],
    "Power BI Developer": [
        "Excel", "Data Modeling", "Data Visualization"
    ],
    "Tableau Developer": [
        "Excel", "Data Analysis", "Data Modeling"
    ],
    "BI Analyst": [
        "Excel", "Communication", "Data Visualization"
    ],
    "Software Test Engineer": [
        "SQL", "API Testing", "Bug Tracking"
    ],
    "Automation Tester": [
        "PyTest", "TestNG", "Git", "Jenkins"
    ],
    "Selenium Tester": [
        "TestNG", "PyTest", "Jenkins", "Git"
    ],
    "Software Development Engineer in Test": [
        "PyTest", "TestNG", "Git"
    ],
    "Performance Test Engineer": [
        "SQL", "Test Automation", "Monitoring"
    ],
    "Security Analyst": [
        "Linux", "Networking", "Network Security"
    ],
    "SOC Analyst": [
        "Networking", "Linux", "Cybersecurity"
    ],
    "Penetration Tester": [
        "Networking", "Linux", "Python"
    ],
    "Application Security Engineer": [
        "Python", "Java", "Cybersecurity"
    ],
    "Network Engineer": [
        "Network Security", "Linux", "Troubleshooting"
    ],
    "Linux System Administrator": [
        "Networking", "Security", "Troubleshooting"
    ],
    "IT Business Analyst": [
        "SQL", "JIRA", "Communication", "Agile"
    ],
    "Scrum Master": [
        "JIRA", "Problem Solving"
    ],
    "Technical Support Engineer": [
        "Linux", "Windows", "SQL", "Communication"
    ],
    "IT Support Engineer": [
        "Linux", "System Administration", "Communication"
    ],
    "Application Support Engineer": [
        "Python", "Linux", "Networking", "SQL"
    ],
    "UI Developer": [
        "React", "Git"
    ],
    "UI/UX Designer": [
        "Interaction Design", "Communication"
    ],
    "UX Researcher": [
        "Figma", "Communication"
    ]
}


# =============================================================
# 5. NORMALIZE EXISTING WEIGHTS
# =============================================================

def _normalize_weight_dictionary(weight_dictionary):
    """
    Convert skill names into canonical skill names.

    If multiple names resolve to the same canonical skill,
    retain the higher weight.
    """
    normalized = {}

    for skill_name, weight in weight_dictionary.items():

        canonical = normalize_skill(skill_name)

        if canonical is None:
            raise ValueError(
                f"Unknown skill in weight configuration: {skill_name}"
            )

        if (
            canonical not in normalized
            or weight > normalized[canonical]
        ):
            normalized[canonical] = weight

    return normalized


# =============================================================
# 6. BUILD COMPLETE ROLE-BASED WEIGHTS
# =============================================================

def _build_skill_weights():
    """
    Build complete weight configurations for every job role.

    Existing configurations are preserved.

    Missing required skills receive:
        Priority skill: 10
        Secondary skill: 8
        Other required skill: 7
    """

    complete_weights = {}

    for role, required_skills in job_domains.items():

        # Step 1: Find the existing configuration.
        existing_weights = None

        for old_role, old_weights in _EXISTING_SKILL_WEIGHTS.items():

            new_role = _ROLE_NAME_MIGRATIONS.get(
                old_role,
                old_role
            )

            if new_role == role:
                existing_weights = old_weights
                break

        # Step 2: Preserve and normalize existing weights.
        if existing_weights:
            role_weights = _normalize_weight_dictionary(
                existing_weights
            )
        else:
            role_weights = {}

        # Step 3: Normalize priority skills.
        priority_skills = {
            normalize_skill(skill)
            for skill in _ROLE_PRIORITY_SKILLS.get(role, [])
        }

        # Step 4: Normalize secondary skills.
        secondary_skills = {
            normalize_skill(skill)
            for skill in _ROLE_SECONDARY_SKILLS.get(role, [])
        }

        # Step 5: Add every required skill.
        for skill_name in required_skills:

            canonical = normalize_skill(skill_name)

            if canonical is None:
                raise ValueError(
                    f"{role}: unknown required skill: {skill_name}"
                )

            # Do not overwrite an existing weight.
            if canonical in role_weights:
                continue

            if canonical in priority_skills:
                weight = 10

            elif canonical in secondary_skills:
                weight = 8

            else:
                weight = 7

            role_weights[canonical] = weight

        complete_weights[role] = role_weights

    return complete_weights


# Build all 82 role configurations.
SKILL_WEIGHTS = _build_skill_weights()


# =============================================================
# 7. DEFAULT WEIGHT
# =============================================================

DEFAULT_SKILL_WEIGHT = 5


# =============================================================
# 8. GET WEIGHTS FOR A ROLE
# =============================================================

def get_skill_weights(job_role):
    """
    Return a copy of the skill weights for a job role.
    """
    if not isinstance(job_role, str) or not job_role.strip():
        raise ValueError("Job role must be a non-empty string.")

    role = job_role.strip()

    if role not in SKILL_WEIGHTS:
        raise ValueError(
            f"No skill weights configured for role: {role}"
        )

    return SKILL_WEIGHTS[role].copy()


# =============================================================
# 9. GET WEIGHT FOR ONE SKILL
# =============================================================

def get_skill_weight(job_role, skill_name):
    """
    Get the weight of a particular skill for a job role.

    Skill aliases are normalized before lookup.
    Unconfigured skills receive DEFAULT_SKILL_WEIGHT.
    """
    role_weights = get_skill_weights(job_role)

    canonical = normalize_skill(skill_name)

    if canonical is None:
        return DEFAULT_SKILL_WEIGHT

    return role_weights.get(
        canonical,
        DEFAULT_SKILL_WEIGHT
    )


# =============================================================
# 10. GET ALL CONFIGURED JOB ROLES
# =============================================================

def get_weighted_job_roles():
    """
    Return all configured job roles.
    """
    return sorted(
        SKILL_WEIGHTS.keys(),
        key=str.casefold
    )


# =============================================================
# 11. CHECK WHETHER A ROLE HAS WEIGHTS
# =============================================================

def has_skill_weights(job_role):
    """
    Check whether a role has a skill-weight configuration.
    """
    if not isinstance(job_role, str):
        return False

    return job_role.strip() in SKILL_WEIGHTS


# =============================================================
# 12. VALIDATE SKILL WEIGHTS
# =============================================================

def validate_skill_weights():
    """
    Validate the complete role-based weight configuration.

    Checks:
        1. Role names are non-empty.
        2. Every role has at least one skill.
        3. Skill names are non-empty strings.
        4. Weights are numeric.
        5. Weights are between 1 and 10.
        6. Configured roles match job_domains.py.
        7. Configured skills are canonical skill names.
    """
    errors = []

    for role, role_weights in SKILL_WEIGHTS.items():

        if not isinstance(role, str) or not role.strip():
            errors.append("Found an empty or invalid job role.")
            continue

        if not isinstance(role_weights, dict) or not role_weights:
            errors.append(
                f"{role}: skill weights must be a non-empty dictionary."
            )
            continue

        for skill, weight in role_weights.items():

            if not isinstance(skill, str) or not skill.strip():
                errors.append(
                    f"{role}: found an empty or invalid skill name."
                )
                continue

            if normalize_skill(skill) != skill:
                errors.append(
                    f"{role}: {skill} is not a canonical skill name."
                )

            if (
                isinstance(weight, bool)
                or not isinstance(weight, (int, float))
            ):
                errors.append(
                    f"{role}: invalid weight for {skill}."
                )
                continue

            if not 1 <= weight <= 10:
                errors.append(
                    f"{role}: weight for {skill} must be between 1 and 10."
                )

    # Check for missing job roles.
    for role in job_domains:
        if role not in SKILL_WEIGHTS:
            errors.append(
                f"{role}: missing skill weight configuration."
            )

    # Check for extra job roles.
    for role in SKILL_WEIGHTS:
        if role not in job_domains:
            errors.append(
                f"{role}: weight configuration has no matching job role."
            )

    return len(errors) == 0, errors


# =============================================================
# 13. GET WEIGHT SUMMARY
# =============================================================

def get_weight_summary(job_role):
    """
    Return summary information for a configured role.
    """
    weights = get_skill_weights(job_role)

    return {
        "job_role": job_role,
        "total_skills": len(weights),
        "highest_weight": max(weights.values()),
        "lowest_weight": min(weights.values()),
        "average_weight": round(
            sum(weights.values()) / len(weights),
            2
        )
    }


# =============================================================
# 14. BACKWARD-COMPATIBLE VARIABLE
# =============================================================

skill_weights = SKILL_WEIGHTS
