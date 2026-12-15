from langchain_huggingface import HuggingFaceEmbeddings
from langchain_experimental.text_splitter import SemanticChunker
from dotenv import load_dotenv

embeddings = HuggingFaceEmbeddings(model="sentence-transformers/all-MiniLM-L6-v2")

load_dotenv()

text_splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=1,
)

sample = """
# Agriculture

Agriculture is one of the oldest and most important industries in the world. Farmers grow crops such as rice, wheat, maize, and vegetables to provide food for communities. Modern farming increasingly uses technology to improve productivity and reduce waste.

Precision agriculture uses GPS, sensors, drones, and satellite images to monitor farmland. These technologies help farmers understand soil conditions, identify crop problems, and manage irrigation more efficiently. Data collected from fields can help determine when crops need water or additional nutrients.

Soil health plays an important role in agricultural productivity. Healthy soil contains organic matter, minerals, microorganisms, and nutrients that support plant growth. Crop rotation, composting, and responsible fertilizer use can help maintain soil quality over time.

# Medicine and Healthcare

Healthcare focuses on preventing diseases, diagnosing medical conditions, and providing treatment to patients. Hospitals, clinics, laboratories, and public health organizations work together to improve community health.

The human circulatory system transports oxygen and nutrients throughout the body. The heart pumps blood through arteries, veins, and capillaries. This system also helps remove carbon dioxide and other waste products from tissues.

Medical imaging allows healthcare professionals to examine internal structures of the human body. X-rays are commonly used to examine bones, while MRI and CT scans provide detailed images of internal organs and tissues. These technologies support diagnosis and treatment planning.

Vaccination helps the immune system recognize specific pathogens. Vaccines prepare the body's immune response to reduce the risk of certain infectious diseases. Immunization programs are an important part of public health.

# Finance and Banking

Finance involves managing money, investments, assets, and financial risks. Individuals use financial planning to manage income, expenses, savings, and future goals. Businesses rely on financial management to maintain operations and support growth.

Commercial banks provide services such as savings accounts, loans, money transfers, and payment processing. When a customer deposits money, the bank records the transaction and updates the account balance. Digital banking allows customers to access many of these services through websites and mobile applications.

Compound interest is calculated on both the original principal and previously accumulated interest. It allows savings to grow over time, depending on the interest rate and compounding frequency. Understanding compound interest is useful when comparing savings accounts and long-term financial products.

Inflation refers to a general increase in the prices of goods and services over time. When inflation rises, the purchasing power of money decreases. Central banks may adjust monetary policy to help maintain price stability.

# Education

Education develops knowledge, skills, creativity, and critical thinking. Schools, colleges, universities, and online learning platforms provide opportunities for people to acquire new knowledge and improve their abilities.

Active learning encourages students to participate through discussions, problem-solving, projects, and practical exercises. Instead of only memorizing information, learners apply concepts to real-world situations.

Online education uses digital platforms to deliver lessons, assignments, assessments, and learning materials. Students can access educational resources from different locations, while instructors can monitor progress and provide feedback.

# Technology and Software Engineering

Software engineering is the process of designing, developing, testing, and maintaining software systems. Developers use programming languages, frameworks, databases, and development tools to build applications that solve specific problems.

Application Programming Interfaces (APIs) allow different software systems to communicate. A REST API commonly uses HTTP methods such as GET, POST, PUT, PATCH, and DELETE to interact with resources.

Cloud computing provides computing resources such as servers, storage, databases, and networking over the internet. Organizations use cloud platforms to deploy applications without maintaining all their own physical infrastructure.

Cybersecurity protects computers, networks, applications, and data from digital threats. Common security practices include strong authentication, access control, encryption, software updates, and regular backups.

# Environmental Science

Climate change refers to long-term changes in global and regional climate patterns. Human activities, especially the burning of fossil fuels, increase greenhouse gas concentrations in the atmosphere and contribute to global warming.

Renewable energy comes from naturally replenished sources such as sunlight, wind, and flowing water. Solar panels convert sunlight into electricity, while wind turbines use moving air to generate electrical power.

Biodiversity describes the variety of living organisms found in ecosystems. Forests, oceans, wetlands, and grasslands support different species and provide essential ecosystem services. Habitat destruction and pollution can threaten biodiversity.

# Conclusion

Different industries use specialized knowledge and technologies to solve their challenges. Agriculture focuses on food production, medicine improves healthcare, finance manages economic resources, education develops human capabilities, software engineering builds digital systems, and environmental science studies the natural world.
"""

docs = text_splitter.create_documents([sample])
print(len(docs))
print(docs)
