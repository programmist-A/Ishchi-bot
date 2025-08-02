import asyncio
from typing import List, Dict, Any
from datetime import datetime

async def jobs():
    """
    Ish o'rinlari ma'lumotlarini qaytaradi.
    Har bir ish uchun batafsil ma'lumotlar, talablar va metadata.
    """
    jobs = [
        {
            "id": 1,
            "name": "Web dasturchi (Frontend / Backend)",
            "category": "Web Development",
            "experience_level": "Junior - Senior",
            "salary_range": "3,000,000 - 8,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "HTML, CSS, JavaScript bilimlari",
                "Frontend ramkalar: React.js, Vue.js, Angular",
                "Backend: Python (Django/Flask), PHP (Laravel), Node.js (Express)",
                "GitHub/GitLab bilan ishlash",
                "Ma'lumotlar bazasi (PostgreSQL, MySQL, MongoDB)",
                "RESTful API va GraphQL",
                "Docker va containerization",
                "CI/CD pipeline tushunchalari",
                "Responsive va mobile-first dizayn",
                "SEO asoslari"
            ],
            "preferred_skills": [
                "TypeScript",
                "Next.js yoki Nuxt.js",
                "Microservices arxitekturasi",
                "AWS/Azure/GCP cloud platformalari",
                "Performance optimization",
                "Testing (Jest, Cypress)"
            ],
            "responsibilities": [
                "Web ilovalar ishlab chiqish",
                "API integratsiyalari",
                "Ma'lumotlar bazasi dizayni",
                "Kod review va refactoring",
                "Texnik hujjatlar yozish"
            ],
            "benefits": [
                "Uzoq masofadan ishlash imkoniyati",
                "Zamonaviy texnologiyalar bilan ishlash",
                "Karyera rivojlanishi",
                "Jamoaviy ishlash tajribasi"
            ]
        },
        {
            "id": 2,
            "name": "Mobil ilova ishlab chiquvchi",
            "category": "Mobile Development",
            "experience_level": "Middle - Senior",
            "salary_range": "4,000,000 - 10,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "Flutter (Dart) yoki React Native",
                "Kotlin/Java (Android) yoki Swift (iOS)",
                "Firebase bilan ishlash",
                "Responsive UI yaratish",
                "Mobile app architecture patterns",
                "State management (Provider, Bloc, Redux)",
                "API integratsiyalari",
                "Push notification tizimlari",
                "App Store va Google Play deployment",
                "Performance optimization"
            ],
            "preferred_skills": [
                "Native Android/iOS development",
                "Cross-platform development",
                "Mobile testing (Espresso, XCTest)",
                "CI/CD for mobile apps",
                "App security best practices",
                "Analytics va crash reporting"
            ],
            "responsibilities": [
                "Mobil ilovalar ishlab chiqish",
                "UI/UX dizayn bilan hamkorlik",
                "App Store optimization",
                "Performance monitoring",
                "Bug fixing va maintenance"
            ],
            "benefits": [
                "Zamonaviy mobile texnologiyalar",
                "App Store va Google Play tajribasi",
                "Cross-platform development",
                "Mobile security bilimlari"
            ]
        },
        {
            "id": 3,
            "name": "Telegram bot ishlab chiquvchi",
            "category": "Bot Development",
            "experience_level": "Junior - Middle",
            "salary_range": "2,500,000 - 6,000,000 UZS",
            "remote_work": True,
            "full_time": False,
            "requirements": [
                "Python va aiogram kutubxonasi",
                "Telegram Bot API ni tushunish",
                "FSM va inline tugmalar bilan ishlash",
                "SQLite yoki PostgreSQL bazasi",
                "Webhook va polling tushunchalari",
                "Inline keyboards va callback queries",
                "File handling (rasmlar, fayllar)",
                "Error handling va logging",
                "Rate limiting va throttling",
                "Bot security best practices"
            ],
            "preferred_skills": [
                "aiogram 3.x versiyasi",
                "Redis cache",
                "Docker deployment",
                "Webhook security",
                "Bot analytics",
                "Multi-language support"
            ],
            "responsibilities": [
                "Telegram botlar ishlab chiqish",
                "Bot funksionalligini kengaytirish",
                "User experience yaxshilash",
                "Bot monitoring va analytics",
                "Documentation yozish"
            ],
            "benefits": [
                "Tezkor natija ko'rish",
                "Kichik loyihalar bilan boshlash",
                "Freelance imkoniyatlari",
                "Bot monetization"
            ]
        },
        {
            "id": 4,
            "name": "IT texnik qo'llab-quvvatlash (Support)",
            "category": "IT Support",
            "experience_level": "Entry - Middle",
            "salary_range": "2,000,000 - 5,000,000 UZS",
            "remote_work": False,
            "full_time": True,
            "requirements": [
                "Windows/Linux OS asoslari",
                "Tarmoqlar: IP, DNS, DHCP tushunchalari",
                "Texnik muammoni hal qilish ko'nikmasi",
                "Helpdesk tizimlari (Jira, Zendesk)",
                "Active Directory va Group Policy",
                "Hardware troubleshooting",
                "Software installation va configuration",
                "Backup va recovery procedures",
                "Network security basics",
                "Customer service skills"
            ],
            "preferred_skills": [
                "PowerShell scripting",
                "Linux command line",
                "Virtualization (VMware, Hyper-V)",
                "Cloud services (Office 365, G Suite)",
                "ITIL framework",
                "Network monitoring tools"
            ],
            "responsibilities": [
                "Texnik muammolarni hal qilish",
                "User training va support",
                "System maintenance",
                "Documentation va procedures",
                "Hardware/software inventory"
            ],
            "benefits": [
                "Stable ish o'rni",
                "Texnik bilimlar rivojlanishi",
                "Customer service tajribasi",
                "IT infrastructure tushunchalari"
            ]
        },
        {
            "id": 5,
            "name": "Grafik dizayner / UI/UX dizayner",
            "category": "Design",
            "experience_level": "Junior - Senior",
            "salary_range": "3,000,000 - 8,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "Figma, Photoshop, Illustrator",
                "UI/UX dizayn asoslari",
                "Raqamli dizayn va mockup ishlari",
                "Responsive interfeys dizayni",
                "Design systems va component libraries",
                "User research va usability testing",
                "Prototyping va wireframing",
                "Color theory va typography",
                "Design thinking methodology",
                "Accessibility standards (WCAG)"
            ],
            "preferred_skills": [
                "Adobe Creative Suite",
                "Sketch yoki Figma advanced features",
                "Motion design va animation",
                "3D modeling (Blender, C4D)",
                "Design handoff tools",
                "User journey mapping"
            ],
            "responsibilities": [
                "UI/UX dizayn loyihalari",
                "Brand identity development",
                "Design system creation",
                "User research va testing",
                "Design documentation"
            ],
            "benefits": [
                "Creative freedom",
                "Portfolio building",
                "Remote work opportunities",
                "Freelance projects"
            ]
        },
        {
            "id": 6,
            "name": "Kiberxavfsizlik mutaxassisi",
            "category": "Cybersecurity",
            "experience_level": "Middle - Senior",
            "salary_range": "5,000,000 - 15,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "Tarmoq xavfsizligi asoslari",
                "Kali Linux va penetration testing",
                "Python skriptlari",
                "Etik xakerlik (OWASP, Burp Suite)",
                "Network protocols va security",
                "Vulnerability assessment",
                "Incident response procedures",
                "Security tools (Nmap, Wireshark)",
                "Cryptography basics",
                "Compliance frameworks (ISO 27001)"
            ],
            "preferred_skills": [
                "Advanced penetration testing",
                "Malware analysis",
                "Forensic analysis",
                "Cloud security (AWS, Azure)",
                "SIEM tools (Splunk, ELK)",
                "Threat hunting"
            ],
            "responsibilities": [
                "Security assessments",
                "Penetration testing",
                "Incident response",
                "Security policy development",
                "Security awareness training"
            ],
            "benefits": [
                "High demand field",
                "Continuous learning",
                "Certification opportunities",
                "Competitive salary"
            ]
        },
        {
            "id": 7,
            "name": "Sun'iy intellekt (AI) loyihalarida yordamchi",
            "category": "Artificial Intelligence",
            "experience_level": "Junior - Middle",
            "salary_range": "4,000,000 - 10,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "Python, Numpy, Pandas, Scikit-learn",
                "TensorFlow yoki PyTorch",
                "Neyron tarmoqlar va NLP",
                "Ma'lumotlar bilan ishlash (CSV, API)",
                "Machine learning algorithms",
                "Data preprocessing va feature engineering",
                "Model evaluation va validation",
                "Statistical analysis",
                "Data visualization (Matplotlib, Seaborn)",
                "Version control (Git)"
            ],
            "preferred_skills": [
                "Deep learning frameworks",
                "Computer vision (OpenCV)",
                "Natural Language Processing",
                "Cloud AI services (AWS, GCP)",
                "MLOps va model deployment",
                "Big data tools (Spark, Hadoop)"
            ],
            "responsibilities": [
                "AI model development",
                "Data analysis va preprocessing",
                "Model training va optimization",
                "Research va experimentation",
                "Documentation va reporting"
            ],
            "benefits": [
                "Cutting-edge technology",
                "Research opportunities",
                "High growth potential",
                "Remote work flexibility"
            ]
        },
        {
            "id": 8,
            "name": "DevOps muhandisi",
            "category": "DevOps",
            "experience_level": "Middle - Senior",
            "salary_range": "6,000,000 - 15,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "Linux system administration",
                "Docker va containerization",
                "Kubernetes orchestration",
                "CI/CD pipelines (Jenkins, GitLab CI)",
                "Cloud platforms (AWS, Azure, GCP)",
                "Infrastructure as Code (Terraform, Ansible)",
                "Monitoring va logging (Prometheus, ELK)",
                "Version control systems (Git)",
                "Network va security basics",
                "Scripting (Bash, Python)"
            ],
            "preferred_skills": [
                "Microservices architecture",
                "Service mesh (Istio)",
                "Database administration",
                "Security automation",
                "Cost optimization",
                "Disaster recovery"
            ],
            "responsibilities": [
                "Infrastructure management",
                "Deployment automation",
                "System monitoring",
                "Security implementation",
                "Performance optimization"
            ],
            "benefits": [
                "High demand skills",
                "Competitive salary",
                "Technology leadership",
                "Continuous learning"
            ]
        },
        {
            "id": 9,
            "name": "Data Scientist",
            "category": "Data Science",
            "experience_level": "Middle - Senior",
            "salary_range": "5,000,000 - 12,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "Python va data science libraries",
                "SQL va database management",
                "Statistical analysis va hypothesis testing",
                "Machine learning algorithms",
                "Data visualization va storytelling",
                "Big data tools (Spark, Hadoop)",
                "A/B testing va experimentation",
                "Business intelligence tools",
                "Data cleaning va preprocessing",
                "Predictive modeling"
            ],
            "preferred_skills": [
                "Deep learning (TensorFlow, PyTorch)",
                "Natural Language Processing",
                "Time series analysis",
                "Cloud platforms (AWS, GCP)",
                "MLOps va model deployment",
                "Advanced statistics"
            ],
            "responsibilities": [
                "Data analysis va insights",
                "Model development",
                "Business recommendations",
                "Data strategy development",
                "Stakeholder communication"
            ],
            "benefits": [
                "High impact role",
                "Data-driven decisions",
                "Continuous learning",
                "Competitive compensation"
            ]
        },
        {
            "id": 10,
            "name": "QA Engineer / Test Automation",
            "category": "Quality Assurance",
            "experience_level": "Junior - Senior",
            "salary_range": "3,000,000 - 8,000,000 UZS",
            "remote_work": True,
            "full_time": True,
            "requirements": [
                "Manual testing methodologies",
                "Test automation frameworks (Selenium, Cypress)",
                "API testing (Postman, RestAssured)",
                "Performance testing (JMeter, LoadRunner)",
                "Mobile testing (Appium)",
                "Test case design va execution",
                "Bug reporting va tracking",
                "Agile/Scrum methodologies",
                "Database testing",
                "Cross-browser testing"
            ],
            "preferred_skills": [
                "Programming languages (Java, Python)",
                "CI/CD integration",
                "Security testing",
                "Accessibility testing",
                "Test data management",
                "Test strategy development"
            ],
            "responsibilities": [
                "Test planning va execution",
                "Automation framework development",
                "Quality metrics tracking",
                "Process improvement",
                "Team collaboration"
            ],
            "benefits": [
                "Quality focus",
                "Automation skills",
                "Process improvement",
                "Team collaboration"
            ]
        }
    ]
    return jobs

async def get_job_by_id(job_id: int) -> Dict[str, Any]:
    """
    ID bo'yicha ish o'rinini qaytaradi.
    """
    all_jobs = await jobs()
    for job in all_jobs:
        if job["id"] == job_id:
            return job
    return None

async def get_jobs_by_category(category: str) -> List[Dict[str, Any]]:
    """
    Kategoriya bo'yicha ish o'rinlarini qaytaradi.
    """
    all_jobs = await jobs()
    return [job for job in all_jobs if job["category"] == category]

async def get_jobs_by_experience_level(level: str) -> List[Dict[str, Any]]:
    """
    Tajriba darajasi bo'yicha ish o'rinlarini qaytaradi.
    """
    all_jobs = await jobs()
    return [job for job in all_jobs if level in job["experience_level"]]

async def get_remote_jobs() -> List[Dict[str, Any]]:
    """
    Uzoq masofadan ishlash imkoniyati bo'lgan ishlarni qaytaradi.
    """
    all_jobs = await jobs()
    return [job for job in all_jobs if job["remote_work"]]

async def get_jobs_by_salary_range(min_salary: int, max_salary: int) -> List[Dict[str, Any]]:
    """
    Maosh oralig'i bo'yicha ish o'rinlarini qaytaradi.
    """
    all_jobs = await jobs()
    filtered_jobs = []
    
    for job in all_jobs:
        # Maosh oralig'ini parse qilish
        salary_range = job["salary_range"]
        salary_parts = salary_range.split(" - ")
        min_job_salary = int(salary_parts[0].replace(",", "").replace(" UZS", ""))
        max_job_salary = int(salary_parts[1].replace(",", "").replace(" UZS", ""))
        
        if min_job_salary >= min_salary and max_job_salary <= max_salary:
            filtered_jobs.append(job)
    
    return filtered_jobs

async def search_jobs(query: str) -> List[Dict[str, Any]]:
    """
    Qidiruv so'zi bo'yicha ish o'rinlarini qaytaradi.
    """
    all_jobs = await jobs()
    query = query.lower()
    results = []
    
    for job in all_jobs:
        if (query in job["name"].lower() or 
            query in job["category"].lower() or
            any(query in req.lower() for req in job["requirements"]) or
            any(query in skill.lower() for skill in job.get("preferred_skills", []))):
            results.append(job)
    
    return results

async def get_job_statistics() -> Dict[str, Any]:
    """
    Ish o'rinlari statistikasini qaytaradi.
    """
    all_jobs = await jobs()
    
    stats = {
        "total_jobs": len(all_jobs),
        "categories": {},
        "experience_levels": {},
        "remote_jobs": len([job for job in all_jobs if job["remote_work"]]),
        "full_time_jobs": len([job for job in all_jobs if job["full_time"]]),
        "average_salary_range": "4,500,000 - 9,000,000 UZS"
    }
    
    # Kategoriyalar bo'yicha statistikalar
    for job in all_jobs:
        category = job["category"]
        if category not in stats["categories"]:
            stats["categories"][category] = 0
        stats["categories"][category] += 1
    
    # Tajriba darajalari bo'yicha statistikalar
    for job in all_jobs:
        level = job["experience_level"]
        if level not in stats["experience_levels"]:
            stats["experience_levels"][level] = 0
        stats["experience_levels"][level] += 1
    
    return stats

# Test funksiyasi
async def test_functions():
    """
    Barcha funksiyalarni test qilish.
    """
    print("=== Ish o'rinlari testi ===")
    
    # Barcha ishlarni olish
    all_jobs = await jobs()
    print(f"Jami ish o'rinlari: {len(all_jobs)}")
    
    # ID bo'yicha qidirish
    job = await get_job_by_id(1)
    if job:
        print(f"ID 1 bo'yicha ish: {job['name']}")
    
    # Kategoriya bo'yicha qidirish
    web_jobs = await get_jobs_by_category("Web Development")
    print(f"Web Development kategoriyasida: {len(web_jobs)} ta ish")
    
    # Uzoq masofadan ishlash
    remote_jobs = await get_remote_jobs()
    print(f"Uzoq masofadan ishlash: {len(remote_jobs)} ta ish")
    
    # Qidiruv
    search_results = await search_jobs("Python")
    print(f"Python bo'yicha qidiruv natijalari: {len(search_results)} ta")
    
    # Statistika
    stats = await get_job_statistics()
    print(f"Statistika: {stats}")

if __name__ == "__main__":
    asyncio.run(test_functions())