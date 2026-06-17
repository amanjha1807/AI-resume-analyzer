
TECHNICAL_SKILLS = [
    # Programming languages
    "python","java","javascript","typescript","c++","c#","go","rust","swift","kotlin",
    "r","scala","matlab","perl","ruby","php","bash","shell","powershell",
    # Web
    "html","css","react","angular","vue","node.js","django","flask","fastapi",
    "express","spring","asp.net","graphql","rest api","soap",
    # Data & ML
    "machine learning","deep learning","neural networks","nlp","computer vision",
    "pandas","numpy","scikit-learn","tensorflow","pytorch","keras","opencv",
    "hugging face","transformers","bert","gpt","llm","rag","langchain",
    # Data engineering
    "sql","mysql","postgresql","mongodb","redis","elasticsearch","cassandra",
    "spark","hadoop","kafka","airflow","dbt","snowflake","bigquery","redshift",
    # Cloud & DevOps
    "aws","azure","gcp","docker","kubernetes","terraform","ansible","jenkins",
    "github actions","ci/cd","linux","git","bash","nginx","apache",
    # Tools & others
    "tableau","power bi","excel","jira","confluence","figma","postman",
    "jupyter","vs code","pycharm","databricks","mlflow","weights and biases",
]

SOFT_SKILLS = [
    "communication","leadership","teamwork","problem solving","critical thinking",
    "time management","project management","agile","scrum","kanban",
    "collaboration","adaptability","creativity","attention to detail",
    "analytical","research","presentation","mentoring","stakeholder management",
]

EDUCATION_KEYWORDS = [
    "bachelor","master","phd","b.tech","m.tech","b.e","m.e","b.sc","m.sc",
    "mba","bca","mca","computer science","information technology","engineering",
    "data science","artificial intelligence","statistics","mathematics","physics",
]

EXPERIENCE_VERBS = [
    "developed","built","designed","implemented","deployed","led","managed",
    "optimized","improved","created","architected","automated","integrated",
    "collaborated","analyzed","researched","mentored","delivered","launched",
]

# Combine all for full skill matching
ALL_SKILLS = list(set(TECHNICAL_SKILLS + SOFT_SKILLS))

print( "Skills DB loaded: {len(TECHNICAL_SKILLS)} technical, {len(SOFT_SKILLS)} soft skills")