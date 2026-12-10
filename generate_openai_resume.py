from fpdf import FPDF


class ResumePDF(FPDF):
    def __init__(self):
        super().__init__()
        self.set_auto_page_break(auto=True, margin=15)

    def section_title(self, title):
        self.set_font("Helvetica", "B", 11)
        self.cell(0, 6, title, new_x="LMARGIN", new_y="NEXT")
        self.set_draw_color(0, 0, 0)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(2)

    def entry_header(self, left, right):
        self.set_font("Helvetica", "B", 10)
        w = self.w - self.l_margin - self.r_margin
        self.cell(w * 0.72, 5, left, new_x="RIGHT")
        self.set_font("Helvetica", "", 9)
        self.cell(w * 0.28, 5, right, align="R", new_x="LMARGIN", new_y="NEXT")

    def entry_subheader(self, left, right=""):
        self.set_font("Helvetica", "I", 9.5)
        w = self.w - self.l_margin - self.r_margin
        self.cell(w * 0.72, 5, left, new_x="RIGHT")
        self.set_font("Helvetica", "", 9)
        self.cell(w * 0.28, 5, right, align="R", new_x="LMARGIN", new_y="NEXT")

    def bullet(self, text):
        self.set_font("Helvetica", "", 9.5)
        x0 = self.l_margin
        self.set_x(x0)
        self.cell(4, 4.5, "-")
        self.set_x(x0 + 5)
        self.multi_cell(self.w - self.r_margin - x0 - 5, 4.5, text)
        self.ln(0.5)

    def skill_line(self, label, value):
        self.set_font("Helvetica", "B", 9.5)
        label_w = self.get_string_width(label) + 2
        self.cell(label_w, 5, label)
        x_after = self.get_x()
        self.set_font("Helvetica", "", 9.5)
        remaining = self.w - self.r_margin - x_after
        self.multi_cell(remaining, 5, value)
        self.set_x(self.l_margin)


pdf = ResumePDF()
pdf.add_page()
pdf.set_margins(14, 12, 14)
pdf.set_y(12)

# Name
pdf.set_font("Helvetica", "B", 16)
pdf.cell(0, 8, "Subrahmanyam Arunachalam", align="C", new_x="LMARGIN", new_y="NEXT")

# Contact
pdf.set_font("Helvetica", "", 9)
pdf.cell(
    0, 5,
    "San Francisco, CA 94107  |  asubrahmanyam1999@gmail.com  |  (979) 450-3363",
    align="C", new_x="LMARGIN", new_y="NEXT",
)
pdf.cell(
    0, 5,
    "linkedin.com/in/subrahmanyam-a  |  github.com/Subrahmanyam2305",
    align="C", new_x="LMARGIN", new_y="NEXT",
)
pdf.ln(2)

# Summary
pdf.section_title("SUMMARY")
pdf.set_font("Helvetica", "", 9.5)
pdf.multi_cell(
    0, 4.5,
    "Forward-deployed AI engineer who builds and ships production AI systems with "
    "enterprise customers. 6+ years across generative AI, agentic systems, LLM "
    "fine-tuning, and reinforcement learning. I work directly with customer engineering "
    "teams to go from use-case selection to production launch, covering architecture, "
    "evaluation, model behavior, cost, and reliability. Published at IEEE INFOCOM and WACV.",
)
pdf.ln(2)

# Technical Skills
pdf.section_title("TECHNICAL SKILLS")
pdf.skill_line(
    "AI/LLM Systems: ",
    "RAG architectures, AI agents, LangGraph, DSPy, prompt engineering, evaluation "
    "frameworks, synthetic data generation, LLM fine-tuning (SFT, RLVR/GRPO, DPO), "
    "vLLM, TensorRT, speculative decoding",
)
pdf.skill_line(
    "Languages & Tools: ",
    "Python, TypeScript, C++, SQL, AWS (Bedrock, SageMaker, EC2), GCP, "
    "Palantir Foundry, Docker, Kubernetes",
)
pdf.skill_line(
    "ML / DL: ",
    "PyTorch, TensorFlow, reinforcement learning (PPO, DQN, DDPG, multi-agent), "
    "computer vision, OpenCV, graph neural networks",
)
pdf.ln(1)

# Experience
pdf.section_title("EXPERIENCE")

# Rackspace
pdf.entry_header("Rackspace Technology", "Feb 2024 - Present")
pdf.entry_subheader("Sr. Forward Deployed ML Engineer", "United States")
pdf.bullet(
    "Lead technical partner for Fortune-500 customer AI deployments. Own the full "
    "cycle from use-case discovery and architecture through prototyping, evaluation, "
    "and production rollout."
)
pdf.bullet(
    "Deployed a production RAG agent for a major retailer (LangGraph, Claude, DSPy, "
    "AWS Bedrock) handling HR and IT queries, cutting 45 person-hours/day. Built the "
    "evaluation pipeline to measure answer quality, latency, and cost before launch."
)
pdf.bullet(
    "Shipped an agentic text-to-SQL system on a complex enterprise schema, combining "
    "LLM prompting, retrieval, and iterative self-correction to reach 80% accuracy. "
    "Worked through schema ambiguity, query safety, and failure modes with the "
    "customer's data team."
)
pdf.bullet(
    "Built AI agents on Palantir Foundry using FEA simulation outputs as verifiable "
    "rewards to optimize solar-tracker designs, compressing a 2-day design cycle to "
    "under 30 minutes."
)
pdf.bullet(
    "Developed an AI modernization pitch selected for the California State Government "
    "Innovation Showcase. Presented alongside Google, Anthropic, and Deloitte."
)
pdf.ln(1)

# Chima
pdf.entry_header("Chima", "Nov 2023 - Feb 2024")
pdf.entry_subheader("AI Engineer", "San Francisco, CA")
pdf.bullet(
    "Fine-tuned Llama-2 7B (SFT + preference alignment) for an enterprise "
    "customer-service chatbot. Managed the full loop: data curation, training, "
    "evaluation, and production deployment."
)
pdf.bullet(
    "Served text, vision, and video LLMs on AWS EC2 with vLLM. Implemented "
    "speculative decoding to cut inference latency 2-4x while keeping output "
    "quality stable."
)
pdf.ln(1)

# TAMU
pdf.entry_header(
    "RL for Mobile Robotic Systems - Texas A&M University",
    "Oct 2021 - Aug 2023",
)
pdf.entry_subheader("AI Research Engineer")
pdf.bullet(
    "Ran multi-agent RL experiments (DQN, DDPG) in stochastic environments, "
    "disproving a published offline RL result through rigorous simulation and "
    "evaluation in LiDAR-based Turtlebot setups (ROS)."
)
pdf.bullet(
    "Co-authored a multi-agent RL framework for 5G video streaming that improved "
    "quality-of-experience 10x (IEEE INFOCOM 2024)."
)
pdf.ln(1)

# AMD
pdf.entry_header("Advanced Micro Devices (AMD)", "May 2022 - Dec 2022")
pdf.entry_subheader("Product Development & BI Engineer", "Austin, TX")
pdf.bullet(
    "Built automated data pipelines (Snowflake, SQL, Python) tracking wafer/die "
    "movement from production to inventory with live dashboards."
)
pdf.ln(1)

# Dhvani
pdf.entry_header("Dhvani Analytic Intelligence", "Aug 2020 - Jul 2021")
pdf.entry_subheader("Software Engineer, Computer Vision", "Chennai, India")
pdf.bullet(
    "Built a deep learning pipeline (semantic segmentation, Mask R-CNN) for "
    "weld defect detection for BMW, reducing processing time 70%."
)
pdf.ln(1)

# Projects
pdf.section_title("PROJECTS")

pdf.entry_header("MolSight: AI Drug-Protein Visualizer", "Sep 2026")
pdf.entry_subheader("Solo project, OpenAI Hackathon 2026")
pdf.bullet(
    "Built a browser-based tool that fetches real 3D protein structures from RCSB "
    "PDB and drug molecules from PubChem, renders them interactively with 3Dmol.js "
    "(cartoon, stick, sphere, surface views), and uses GPT-6 Astra to analyze "
    "binding sites, residue-level interactions, affinities, and clinical relevance."
)
pdf.bullet(
    "Motivated by computational DTI prediction research like LinkDTI (bioRxiv 2026), "
    "which uses graph neural networks on heterogeneous biomedical knowledge graphs "
    "to predict novel drug-target interactions. MolSight serves as the visual and "
    "analytical layer for researchers to inspect and validate predicted interactions."
)
pdf.ln(1)

# Education
pdf.section_title("EDUCATION")
pdf.entry_header("Texas A&M University, College Station", "Dec 2023")
pdf.entry_subheader("MS in Computer Engineering  |  GPA: 3.88 / 4.0")
pdf.ln(1)
pdf.entry_header(
    "National Institute of Technology, Tiruchirappalli", "May 2020"
)
pdf.entry_subheader(
    "B.Tech in Instrumentation & Control Engineering  |  GPA: 4.0 / 4.0"
)
pdf.ln(2)

# Publications
pdf.section_title("PUBLICATIONS")
pdf.bullet(
    "A Multi-Agent View of Wireless Video Streaming with Delayed Client-Feedback "
    "- IEEE INFOCOM, Vancouver, May 2024"
)
pdf.bullet(
    "Going Much Wider with Deep Networks for Image Super-Resolution "
    "- IEEE WACV, Colorado, Mar 2020"
)
pdf.bullet(
    "Deep Self-Attention Network for Facial Emotion Recognition "
    "- Elsevier CoCoNet, Trivandrum, Dec 2019"
)

out_path = "/Users/subrahmanyam/Documents/personal/astra-hack/Subrahmanyam_Arunachalam_OpenAI.pdf"
pdf.output(out_path)
print(f"Saved to {out_path}")
