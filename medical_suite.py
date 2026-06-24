
import streamlit as st
import requests
import time

st.set_page_config(
    page_title="Medical AI Suite",
    page_icon="🏥",
    layout="wide"
)

st.markdown("""
<style>
    .header-box {
        background: #0F6E56;
        color: white;
        padding: 2rem;
        border-radius: 15px;
        text-align: center;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border-left: 4px solid #0F6E56;
        margin: 0.5rem 0;
    }
    .stat-box {
        background: #E1F5EE;
        padding: 1rem;
        border-radius: 10px;
        text-align: center;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class='header-box'>
    <h1>🏥 Medical AI Suite</h1>
    <p>Professional Healthcare AI Tools</p>
    <p>Built by Ramsha | Biochemistry + AI Developer</p>
</div>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.markdown("""
    <div class='stat-box'>
        <h2>5</h2>
        <p>AI Apps</p>
    </div>""", unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class='stat-box'>
        <h2>35M+</h2>
        <p>Research Papers</p>
    </div>""", unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class='stat-box'>
        <h2>100K+</h2>
        <p>Medicines</p>
    </div>""", unsafe_allow_html=True)
with col4:
    st.markdown("""
    <div class='stat-box'>
        <h2>24/7</h2>
        <p>Available</p>
    </div>""", unsafe_allow_html=True)

st.divider()

tab1, tab2, tab3 = st.tabs([
    "Medicine Search",
    "Research Search",
    "Contact"
])

with tab1:
    st.header("Search Any Medicine")
    
    pakistan_medicines = {
        "panadol": {"brand":"Panadol","generic":"Paracetamol","dose":"500mg","use":"Fever and pain","warning":"Max 4g daily"},
        "brufen": {"brand":"Brufen","generic":"Ibuprofen","dose":"400mg","use":"Pain and inflammation","warning":"Take after food"},
        "glucophage": {"brand":"Glucophage","generic":"Metformin","dose":"500mg","use":"Type 2 Diabetes","warning":"Monitor kidneys"},
        "risek": {"brand":"Risek","generic":"Omeprazole","dose":"20mg","use":"Acidity and ulcers","warning":"Take before breakfast"},
        "augmentin": {"brand":"Augmentin","generic":"Amoxicillin+Clavulanate","dose":"625mg","use":"Bacterial infections","warning":"Complete full course"},
        "flagyl": {"brand":"Flagyl","generic":"Metronidazole","dose":"400mg","use":"Infections","warning":"Avoid alcohol"}
    }
    
    medicine = st.text_input(
        "Medicine name:",
        placeholder="e.g. Panadol, Brufen, Glucophage"
    )
    
    if st.button("Search Medicine", type="primary"):
        if medicine:
            with st.spinner(f"Searching for {medicine}..."):
                time.sleep(0.5)
                key = medicine.lower().strip()
                
                if key in pakistan_medicines:
                    med = pakistan_medicines[key]
                    st.success(f"Found: {med['brand']}!")
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.subheader("Information")
                        st.write("Brand:", med["brand"])
                        st.write("Generic:", med["generic"])
                        st.write("Dose:", med["dose"])
                    with col2:
                        st.subheader("Usage")
                        st.info("Use: " + med["use"])
                        st.warning("Warning: " + med["warning"])
                    
                    st.error("Always consult your doctor!")
                else:
                    st.info("Searching FDA database...")
                    try:
                        response = requests.get(
                            f"https://api.fda.gov/drug/label.json?search={medicine}&limit=1",
                            timeout=15
                        )
                        data = response.json()
                        if "results" in data:
                            drug = data["results"][0]
                            openfda = drug.get("openfda", {})
                            st.success("Found in FDA database!")
                            if "brand_name" in openfda:
                                st.write("Brand:", openfda["brand_name"][0])
                            if "generic_name" in openfda:
                                st.write("Generic:", openfda["generic_name"][0])
                            if "purpose" in drug:
                                st.info("Purpose: " + drug["purpose"][0][:200])
                            st.error("Always consult your doctor!")
                        else:
                            st.error("Medicine not found!")
                    except:
                        st.error("Search failed! Try again.")
        else:
            st.warning("Please enter medicine name!")

with tab2:
    st.header("Search Research Papers")
    
    topic = st.text_input(
        "Research topic:",
        placeholder="e.g. Diabetes Pakistan 2024"
    )
    
    num = st.selectbox("Results:", [3, 5, 10])
    
    if st.button("Search PubMed", type="primary"):
        if topic:
            with st.spinner(f"Searching PubMed for {topic}..."):
                try:
                    response = requests.get(
                        f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&term={topic}&retmax={num}&retmode=json",
                        timeout=15
                    )
                    data = response.json()
                    ids = data["esearchresult"]["idlist"]
                    count = data["esearchresult"]["count"]
                    
                    st.success(f"Found {count} papers!")
                    
                    for i, paper_id in enumerate(ids, 1):
                        time.sleep(0.3)
                        try:
                            detail = requests.get(
                                f"https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esummary.fcgi?db=pubmed&id={paper_id}&retmode=json",
                                timeout=10
                            )
                            paper = detail.json()["result"][paper_id]
                            
                            with st.expander(
                                f"Paper {i}: {paper['title'][:70]}..."
                            ):
                                st.write("Title:", paper["title"])
                                st.write("Journal:", paper["fulljournalname"])
                                st.write("Date:", paper["pubdate"])
                                st.markdown(f"[Read Paper](https://pubmed.ncbi.nlm.nih.gov/{paper_id}/)")
                        except:
                            st.warning(f"Could not load Paper {i}")
                except:
                    st.error("Search failed! Try again.")
        else:
            st.warning("Please enter a topic!")

with tab3:
    st.header("Contact & Hire Me!")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("About Me")
        st.write("""
        I am Ramsha — a Biochemistry 
        graduate from Bahawalpur, Pakistan.
        
        I build AI-powered healthcare 
        solutions combining my medical 
        knowledge with Python and AI!
        """)
        
        st.subheader("Services")
        st.markdown("""
        - Medical AI Chatbots
        - Drug Information Systems
        - Research Paper Tools
        - Lab Report Analyzers
        - Custom Healthcare Apps
        """)
    
    with col2:
        st.subheader("Get In Touch")
        st.info("Email: ramshaali710@gmail.com")
        st.info("GitHub: ramshaali710-ux")
        st.info("Location: Bahawalpur, Pakistan")
        
        st.subheader("Pricing")
        st.success("Basic App: Rs 10,000 - 20,000")
        st.success("Standard App: Rs 20,000 - 50,000")
        st.success("Premium App: Rs 50,000 - 100,000")
        
        st.warning("First consultation FREE!")

st.divider()
st.caption("Medical AI Suite — Built by Ramsha | Biochemistry + AI Developer")
