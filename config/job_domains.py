
"""
ResumeIQ - Job Domain Configuration
-----------------------------------
Contains predefined technology and IT job roles with their
corresponding required skills.

Important:
- Keep role names consistent across job_domains.py and skill_weights.py.
- Skill names should match the canonical names in skills.py.
- These are baseline skill profiles, not rigid hiring requirements.
- HR users can customize requirements through the application.
"""

job_domains = {

    # =========================================================
    # 1. DATA SCIENCE AND DATA ANALYTICS
    # =========================================================

    "Data Scientist": [
        "Python", "SQL", "Statistics", "Probability",
        "Machine Learning", "Deep Learning",
        "Pandas", "NumPy", "Scikit-learn",
        "Data Visualization", "Feature Engineering",
        "Exploratory Data Analysis", "Model Evaluation"
    ],

    "Junior Data Scientist": [
        "Python", "SQL", "Statistics",
        "Pandas", "NumPy", "Data Analysis",
        "Machine Learning", "Scikit-learn",
        "Data Visualization", "Exploratory Data Analysis"
    ],

    "Data Analyst": [
        "Python", "SQL", "Excel", "Statistics",
        "Power BI", "Tableau", "Pandas",
        "Data Analysis", "Data Visualization",
        "Exploratory Data Analysis"
    ],

    "Business Data Analyst": [
        "SQL", "Excel", "Power BI",
        "Statistics", "Data Analysis",
        "Data Visualization", "Business Analysis",
        "Requirements Gathering", "Communication"
    ],

    "Product Analyst": [
        "SQL", "Python", "Excel", "Statistics",
        "Data Analysis", "Data Visualization",
        "A/B Testing", "Product Analytics",
        "Power BI", "Communication"
    ],

    "Marketing Data Analyst": [
        "SQL", "Excel", "Python",
        "Google Analytics", "Data Analysis",
        "Statistics", "Data Visualization",
        "Power BI", "Marketing Analytics"
    ],

    "Financial Data Analyst": [
        "Excel", "SQL", "Python", "Statistics",
        "Financial Analysis", "Power BI",
        "Data Analysis", "Data Visualization"
    ],

    "Quantitative Analyst": [
        "Python", "R", "Statistics", "Probability",
        "Linear Algebra", "Calculus",
        "Financial Modeling", "Machine Learning",
        "Time Series Analysis"
    ],

    # =========================================================
    # 2. ARTIFICIAL INTELLIGENCE AND MACHINE LEARNING
    # =========================================================

    "Machine Learning Engineer": [
        "Python", "Machine Learning", "Deep Learning",
        "Scikit-learn", "TensorFlow", "PyTorch",
        "Feature Engineering", "Model Evaluation",
        "Model Deployment", "MLOps", "SQL"
    ],

    "AI Engineer": [
        "Python", "Artificial Intelligence",
        "Machine Learning", "Deep Learning",
        "TensorFlow", "PyTorch", "NLP",
        "Generative AI", "Model Deployment"
    ],

    "Junior Machine Learning Engineer": [
        "Python", "Machine Learning",
        "Scikit-learn", "Pandas", "NumPy",
        "Statistics", "Deep Learning",
        "Model Evaluation"
    ],

    "Deep Learning Engineer": [
        "Python", "Deep Learning",
        "Neural Networks", "TensorFlow",
        "PyTorch", "CNN", "RNN",
        "Computer Vision", "NLP"
    ],

    "NLP Engineer": [
        "Python", "NLP", "Natural Language Processing",
        "Deep Learning", "Transformers",
        "BERT", "PyTorch", "TensorFlow",
        "Text Processing", "Hugging Face"
    ],

    "Computer Vision Engineer": [
        "Python", "Computer Vision",
        "OpenCV", "Deep Learning",
        "CNN", "TensorFlow", "PyTorch",
        "Image Processing", "Object Detection"
    ],

    "Generative AI Engineer": [
        "Python", "Generative AI", "LLM",
        "Large Language Models", "LangChain",
        "Prompt Engineering", "RAG",
        "Vector Database", "OpenAI API",
        "Hugging Face"
    ],

    "LLM Engineer": [
        "Python", "Large Language Models", "LLM",
        "Generative AI", "Transformers",
        "Prompt Engineering", "RAG",
        "Vector Database", "LangChain",
        "Model Fine-tuning"
    ],

    "AI Research Engineer": [
        "Python", "Artificial Intelligence",
        "Machine Learning", "Deep Learning",
        "Linear Algebra", "Statistics",
        "PyTorch", "TensorFlow",
        "Research Methodology"
    ],

    # =========================================================
    # 3. SOFTWARE DEVELOPMENT AND PROGRAMMING
    # =========================================================

    "Software Engineer": [
        "Python", "Java", "C++", "Data Structures",
        "Algorithms", "Object-Oriented Programming",
        "SQL", "Git", "Problem Solving",
        "Software Development"
    ],

    "Junior Software Developer": [
        "Python", "Java", "C", "Data Structures",
        "Algorithms", "Object-Oriented Programming",
        "SQL", "Git", "Problem Solving"
    ],

    "Python Developer": [
        "Python", "Object-Oriented Programming",
        "Django", "Flask", "FastAPI",
        "SQL", "REST API", "Git", "GitHub",
        "Unit Testing"
    ],

    "Java Developer": [
        "Java", "Object-Oriented Programming",
        "Spring Boot", "Spring Framework",
        "Hibernate", "SQL", "Maven",
        "REST API", "Git", "JUnit"
    ],

    "C Developer": [
        "C", "Data Structures", "Algorithms",
        "Pointers", "Memory Management",
        "Operating Systems", "Debugging",
        "Problem Solving"
    ],

    "C++ Developer": [
        "C++", "Object-Oriented Programming",
        "Data Structures", "Algorithms",
        "STL", "Memory Management",
        "Multithreading", "Git"
    ],

    "C# Developer": [
        "C#", ".NET", "ASP.NET Core",
        "Object-Oriented Programming",
        "SQL Server", "Entity Framework",
        "REST API", "Git"
    ],

    "Go Developer": [
        "Go", "Golang", "REST API",
        "Microservices", "Concurrency",
        "Docker", "SQL", "Git"
    ],

    "Software Development Engineer": [
        "Python", "Java", "C++",
        "Data Structures", "Algorithms",
        "Object-Oriented Programming",
        "System Design", "SQL", "Git"
    ],

    "Backend Developer": [
        "Python", "Java", "Node.js",
        "Django", "Flask", "FastAPI",
        "REST API", "SQL", "MongoDB",
        "Authentication", "Git"
    ],

    # =========================================================
    # 4. WEB DEVELOPMENT
    # =========================================================

    "Frontend Developer": [
        "HTML", "CSS", "JavaScript",
        "React", "Angular", "TypeScript",
        "Responsive Design", "REST API",
        "Git", "UI Development"
    ],

    "Backend Web Developer": [
        "Python", "JavaScript", "Node.js",
        "Express.js", "Django", "Flask",
        "FastAPI", "REST API", "SQL",
        "MongoDB", "Authentication"
    ],

    "Full Stack Developer": [
        "HTML", "CSS", "JavaScript",
        "React", "Node.js", "Express.js",
        "MongoDB", "SQL", "REST API",
        "Git", "Responsive Design"
    ],

    "React Developer": [
        "HTML", "CSS", "JavaScript",
        "React", "TypeScript", "Redux",
        "REST API", "Git", "Responsive Design"
    ],

    "Angular Developer": [
        "HTML", "CSS", "JavaScript",
        "TypeScript", "Angular",
        "RxJS", "REST API", "Git"
    ],

    "Node.js Developer": [
        "JavaScript", "Node.js", "Express.js",
        "REST API", "MongoDB", "SQL",
        "Authentication", "Git"
    ],

    # =========================================================
    # 5. DATA ENGINEERING AND BIG DATA
    # =========================================================

    "Data Engineer": [
        "Python", "SQL", "Apache Spark",
        "Hadoop", "Kafka", "ETL",
        "Data Pipeline", "Data Warehouse",
        "Airflow", "AWS"
    ],

    "Junior Data Engineer": [
        "Python", "SQL", "ETL",
        "Data Pipeline", "Pandas",
        "Apache Spark", "Data Warehouse",
        "Git"
    ],

    "Big Data Engineer": [
        "Python", "Java", "Apache Spark",
        "Hadoop", "Kafka", "Hive",
        "Distributed Computing",
        "Data Pipeline", "SQL"
    ],

    "ETL Developer": [
        "SQL", "Python", "ETL",
        "Data Pipeline", "Data Warehouse",
        "Informatica", "Apache Airflow",
        "Data Integration"
    ],

    "Analytics Engineer": [
        "SQL", "Python", "dbt",
        "Data Warehouse", "Data Modeling",
        "Data Transformation", "Git",
        "Snowflake", "Data Quality"
    ],

    "Data Warehouse Developer": [
        "SQL", "Data Warehouse",
        "Data Modeling", "ETL",
        "Snowflake", "Amazon Redshift",
        "Oracle", "Database Design"
    ],

    # =========================================================
    # 6. CLOUD COMPUTING
    # =========================================================

    "Cloud Engineer": [
        "AWS", "Azure", "Google Cloud Platform",
        "Cloud Computing", "Linux",
        "Docker", "Kubernetes",
        "Networking", "Terraform"
    ],

    "AWS Cloud Engineer": [
        "AWS", "EC2", "S3", "Lambda",
        "IAM", "VPC", "CloudFormation",
        "Docker", "Linux", "Networking"
    ],

    "Azure Cloud Engineer": [
        "Azure", "Azure DevOps",
        "Azure Virtual Machines",
        "Azure Storage", "Azure Functions",
        "Networking", "Linux", "Docker"
    ],

    "Google Cloud Engineer": [
        "Google Cloud Platform", "GCP",
        "Compute Engine", "Cloud Storage",
        "BigQuery", "Kubernetes",
        "Docker", "Networking"
    ],

    "Cloud Architect": [
        "AWS", "Azure", "Google Cloud Platform",
        "Cloud Architecture", "Microservices",
        "Networking", "Security",
        "Kubernetes", "Terraform"
    ],

    # =========================================================
    # 7. DEVOPS AND SITE RELIABILITY
    # =========================================================

    "DevOps Engineer": [
        "Linux", "Docker", "Kubernetes",
        "Jenkins", "CI/CD", "Git",
        "AWS", "Terraform", "Python",
        "Monitoring"
    ],

    "Junior DevOps Engineer": [
        "Linux", "Git", "Docker",
        "Jenkins", "CI/CD", "Python",
        "AWS", "Shell Scripting"
    ],

    "Site Reliability Engineer": [
        "Linux", "Python", "Go",
        "Kubernetes", "Docker",
        "Monitoring", "Prometheus",
        "Grafana", "Cloud Computing",
        "Incident Management"
    ],

    "Platform Engineer": [
        "Linux", "Kubernetes", "Docker",
        "Terraform", "CI/CD",
        "Cloud Computing", "Python",
        "Infrastructure Automation"
    ],

    "Build and Release Engineer": [
        "Git", "Jenkins", "CI/CD",
        "Linux", "Docker",
        "Build Automation", "Release Management",
        "Python"
    ],

    # =========================================================
    # 8. DATABASE AND SQL
    # =========================================================

    "SQL Developer": [
        "SQL", "MySQL", "PostgreSQL",
        "Oracle", "SQL Server",
        "Database Design", "Stored Procedures",
        "Query Optimization"
    ],

    "Database Administrator": [
        "SQL", "MySQL", "PostgreSQL",
        "Oracle", "SQL Server",
        "Database Administration",
        "Backup and Recovery",
        "Database Security", "Performance Tuning"
    ],

    "Database Developer": [
        "SQL", "MySQL", "PostgreSQL",
        "Oracle", "Database Design",
        "Stored Procedures", "Query Optimization",
        "Data Modeling"
    ],

    "NoSQL Database Engineer": [
        "MongoDB", "Redis", "Cassandra",
        "NoSQL", "Database Design",
        "Data Modeling", "Python",
        "Database Performance"
    ],

    # =========================================================
    # 9. BUSINESS INTELLIGENCE AND VISUALIZATION
    # =========================================================

    "BI Developer": [
        "SQL", "Power BI", "Tableau",
        "Excel", "Data Visualization",
        "Data Modeling", "DAX",
        "Business Intelligence"
    ],

    "Power BI Developer": [
        "Power BI", "DAX", "Power Query",
        "SQL", "Excel", "Data Modeling",
        "Data Visualization", "Dashboard Development"
    ],

    "Tableau Developer": [
        "Tableau", "SQL", "Excel",
        "Data Visualization", "Data Analysis",
        "Dashboard Development", "Data Modeling"
    ],

    "BI Analyst": [
        "SQL", "Power BI", "Tableau",
        "Excel", "Data Analysis",
        "Business Intelligence",
        "Data Visualization", "Communication"
    ],

    # =========================================================
    # 10. SOFTWARE TESTING AND QUALITY ASSURANCE
    # =========================================================

    "QA Engineer": [
        "Software Testing", "Manual Testing",
        "Test Cases", "Bug Tracking",
        "SDLC", "STLC", "SQL",
        "API Testing", "Postman"
    ],

    "Software Test Engineer": [
        "Software Testing", "Manual Testing",
        "Automation Testing", "Test Cases",
        "Bug Tracking", "Selenium",
        "SQL", "API Testing"
    ],

    "Automation Tester": [
        "Python", "Java", "Selenium",
        "Automation Testing", "PyTest",
        "TestNG", "API Testing",
        "Git", "Jenkins"
    ],

    "Selenium Tester": [
        "Selenium", "Java", "Python",
        "Automation Testing", "TestNG",
        "PyTest", "XPath", "Jenkins",
        "Web Testing"
    ],

    "Software Development Engineer in Test": [
        "Python", "Java", "Selenium",
        "Automation Testing", "API Testing",
        "PyTest", "TestNG", "CI/CD",
        "Git", "Software Testing"
    ],

    "Performance Test Engineer": [
        "Performance Testing", "JMeter",
        "Load Testing", "Stress Testing",
        "Monitoring", "SQL",
        "Test Automation"
    ],

    # =========================================================
    # 11. CYBERSECURITY
    # =========================================================

    "Cybersecurity Analyst": [
        "Cybersecurity", "Network Security",
        "Linux", "Networking",
        "Security Monitoring", "SIEM",
        "Incident Response", "Vulnerability Assessment"
    ],

    "Security Analyst": [
        "Cybersecurity", "SIEM",
        "Network Security", "Linux",
        "Threat Detection", "Incident Response",
        "Vulnerability Assessment"
    ],

    "SOC Analyst": [
        "Cybersecurity", "SIEM",
        "Log Analysis", "Threat Detection",
        "Incident Response", "Networking",
        "Linux", "Security Monitoring"
    ],

    "Penetration Tester": [
        "Penetration Testing", "Ethical Hacking",
        "Networking", "Linux",
        "Web Application Security",
        "OWASP", "Python", "Vulnerability Assessment"
    ],

    "Application Security Engineer": [
        "Application Security", "Cybersecurity",
        "OWASP", "Python", "Java",
        "Secure Coding", "Penetration Testing",
        "Vulnerability Assessment"
    ],

    # =========================================================
    # 12. NETWORKING AND SYSTEM ADMINISTRATION
    # =========================================================

    "Network Engineer": [
        "Networking", "TCP/IP",
        "Routing", "Switching",
        "Cisco", "Network Security",
        "Linux", "Troubleshooting"
    ],

    "System Administrator": [
        "Linux", "Windows Server",
        "System Administration",
        "Networking", "Shell Scripting",
        "PowerShell", "Server Management",
        "Troubleshooting"
    ],

    "Linux System Administrator": [
        "Linux", "Shell Scripting",
        "Bash", "Networking",
        "Server Management", "System Administration",
        "Security", "Troubleshooting"
    ],

    # =========================================================
    # 13. BUSINESS ANALYSIS AND PRODUCT MANAGEMENT
    # =========================================================

    "Business Analyst": [
        "Excel", "SQL", "Power BI",
        "Tableau", "Data Analysis",
        "Business Analysis", "Requirements Gathering",
        "Documentation", "Communication"
    ],

    "IT Business Analyst": [
        "Business Analysis", "SQL",
        "Requirements Gathering",
        "Documentation", "Agile",
        "JIRA", "Process Modeling",
        "Communication"
    ],

    "Product Manager": [
        "Product Management", "Product Strategy",
        "Market Research", "Agile",
        "JIRA", "Data Analysis",
        "Communication", "Project Management"
    ],

    "Project Manager": [
        "Project Management", "Agile",
        "Scrum", "JIRA", "Risk Management",
        "Planning", "Communication",
        "Leadership"
    ],

    "Scrum Master": [
        "Agile", "Scrum", "JIRA",
        "Sprint Planning", "Team Management",
        "Communication", "Problem Solving"
    ],

    # =========================================================
    # 14. TECHNICAL SUPPORT AND IT OPERATIONS
    # =========================================================

    "Technical Support Engineer": [
        "Troubleshooting", "Networking",
        "Linux", "Windows",
        "Technical Support", "SQL",
        "Communication", "Problem Solving"
    ],

    "IT Support Engineer": [
        "Windows", "Linux", "Networking",
        "Hardware Troubleshooting",
        "Software Troubleshooting",
        "System Administration", "Communication"
    ],

    "Application Support Engineer": [
        "SQL", "Linux", "Python",
        "Application Support", "Troubleshooting",
        "Log Analysis", "Networking",
        "Incident Management"
    ],

    # =========================================================
    # 15. UI/UX AND DESIGN
    # =========================================================

    "UI Developer": [
        "HTML", "CSS", "JavaScript",
        "Responsive Design", "React",
        "UI Development", "Git"
    ],

    "UI/UX Designer": [
        "UI Design", "UX Design",
        "Figma", "Wireframing",
        "Prototyping", "User Research",
        "Interaction Design"
    ],

    "UX Researcher": [
        "UX Research", "User Research",
        "Usability Testing", "Figma",
        "Research Methodology",
        "Data Analysis", "Communication"
    ]
}


# =============================================================
# HELPER FUNCTION
# =============================================================

def get_job_domains():
    """
    Return all available job-domain names.

    Returns:
        list: Alphabetically sorted job-domain names.
    """
    return sorted(job_domains.keys())


def get_required_skills(domain):
    """
    Return the required skills for a selected job domain.

    Args:
        domain (str): Name of the selected job role.

    Returns:
        list: Required skills for that role.

    Raises:
        ValueError: If the requested job domain does not exist.
    """
    if domain not in job_domains:
        raise ValueError(
            f"Unknown job domain: {domain}. "
            "Please select a valid job role."
        )

    # Return a copy so callers cannot accidentally modify
    # the original job-domain configuration.
    return job_domains[domain].copy()


def get_domain_count():
    """
    Return the total number of predefined job domains.
    """
    return len(job_domains)
