import streamlit as st
import asyncio
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Any
from pydantic import BaseModel, Field
import time

# Configure page
st.set_page_config(
    page_title="RFP Automation System",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .agent-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        margin: 10px 0;
    }
    .status-success {
        color: #28a745;
        font-weight: bold;
    }
    .status-running {
        color: #ffc107;
        font-weight: bold;
    }
    .proposal-box {
        background: #f8f9fa;
        padding: 20px;
        border-left: 4px solid #667eea;
        border-radius: 5px;
        margin: 10px 0;
    }
    </style>
    """, unsafe_allow_html=True)

# --- Data Models ---

class RFPDocument(BaseModel):
    id: str
    title: str
    source: str
    download_url: str
    timestamp: datetime = Field(default_factory=datetime.now)

class AnalysisReport(BaseModel):
    rfp_id: str
    tech_criteria: List[str]
    eligibility_criteria: List[str]
    functional_requirements: List[str]
    deadlines: Dict[str, datetime]

class GapAnalysis(BaseModel):
    rfp_id: str
    met_requirements: List[str]
    gaps: List[str]
    recommendations: List[str]

class CompetitiveIntel(BaseModel):
    rfp_id: str
    past_winners: List[str]
    competitor_strategies: Dict[str, str]
    market_trends: List[str]

class Proposal(BaseModel):
    rfp_id: str
    type: str
    content: str
    status: str = "Draft"

# --- Base Agent ---

class RFPAgent:
    def __init__(self, name: str):
        self.name = name

    async def log_action(self, action: str):
        await asyncio.sleep(0.5)
        return f"{self.name}: {action}"

# --- Agent Implementations ---

class DiscoveryAgent(RFPAgent):
    async def run(self) -> RFPDocument:
        await self.log_action("Monitoring RFP portals...")
        rfp = RFPDocument(
            id="RFP-2026-001",
            title="Enterprise Cloud Infrastructure Modernization",
            source="GovPortals",
            download_url="https://example.com/rfp/2026-001.pdf"
        )
        await self.log_action(f"New RFP detected: {rfp.title}")
        return rfp

class AnalysisAgent(RFPAgent):
    async def run(self, rfp: RFPDocument) -> AnalysisReport:
        await self.log_action(f"Parsing {rfp.title}...")
        report = AnalysisReport(
            rfp_id=rfp.id,
            tech_criteria=["Kubernetes", "Multi-cloud", "Zero Trust Security"],
            eligibility_criteria=["ISO 27001", "5+ years experience"],
            functional_requirements=["Auto-scaling", "Disaster Recovery", "API Gateway"],
            deadlines={
                "Submission": datetime.now() + timedelta(days=30),
                "Q&A": datetime.now() + timedelta(days=10)
            }
        )
        await self.log_action("Extraction complete")
        return report

class ComparisonAgent(RFPAgent):
    async def run(self, report: AnalysisReport) -> GapAnalysis:
        await self.log_action("Loading internal product docs...")
        gap_analysis = GapAnalysis(
            rfp_id=report.rfp_id,
            met_requirements=["Kubernetes", "API Gateway"],
            gaps=["Zero Trust Security implementation", "Multi-cloud dashboard"],
            recommendations=["Partner with SecurityX", "Accelerate CloudSync module"]
        )
        await self.log_action("Gap Analysis Report generated")
        return gap_analysis

class CommsAgent(RFPAgent):
    async def run(self, report: AnalysisReport):
        await self.log_action("Composing stakeholder emails...")
        await self.log_action("Distributing expected inputs...")
        await self.log_action("Scheduling reminders")
        return "Stakeholders Notified"

class IntelAgent(RFPAgent):
    async def run(self, rfp_id: str) -> CompetitiveIntel:
        await self.log_action("Scouting internet for past RFPs...")
        intel = CompetitiveIntel(
            rfp_id=rfp_id,
            past_winners=["CloudCorp", "DataSystems"],
            competitor_strategies={"CloudCorp": "Aggressive pricing", "DataSystems": "Custom support"},
            market_trends=["Shift to serverless", "AI-driven monitoring"]
        )
        await self.log_action("Competitive Strategy Report compiled")
        return intel

class TechnicalAgent(RFPAgent):
    async def run(self, gap_analysis: GapAnalysis, intel: CompetitiveIntel) -> Proposal:
        await self.log_action("Reviewing architecture diagrams...")
        content = f"**Technical Proposal for {gap_analysis.rfp_id}**\n\n"
        content += f"**Architecture:** Multi-cloud with {', '.join(gap_analysis.met_requirements)}\n\n"
        content += f"**Strategy:** Addressing {', '.join(gap_analysis.gaps)} using {intel.market_trends[0]}\n\n"
        content += "**Key Features:**\n"
        content += "- Kubernetes orchestration for container management\n"
        content += "- API Gateway for seamless integration\n"
        content += "- Disaster recovery mechanisms\n"
        content += "- Auto-scaling capabilities\n"
        proposal = Proposal(rfp_id=gap_analysis.rfp_id, type="Technical", content=content)
        await self.log_action("Full Technical Proposal drafted")
        return proposal

class CommercialAgent(RFPAgent):
    async def run(self, gap_analysis: GapAnalysis, tech_proposal: Proposal) -> Proposal:
        await self.log_action("Loading cost estimation template...")
        content = f"**Commercial Proposal for {gap_analysis.rfp_id}**\n\n"
        content += "**Pricing Model:**\n"
        content += "- Base License: $50,000/year\n"
        content += "- Premium Support: $15,000/year\n"
        content += "- Implementation Services: $25,000 (one-time)\n\n"
        content += "**Terms & Conditions:**\n"
        content += "- Standard SaaS agreement\n"
        content += "- 99.9% uptime SLA\n"
        content += "- 24/7 technical support\n"
        content += "- Annual review and optimization\n"
        proposal = Proposal(rfp_id=gap_analysis.rfp_id, type="Commercial", content=content)
        await self.log_action("Full Commercial Proposal drafted")
        return proposal

# --- Workflow Orchestrator ---

class RFPWorkflowOrchestrator:
    def __init__(self):
        self.agent1 = DiscoveryAgent("Agent 1: Discovery & Intake")
        self.agent2 = AnalysisAgent("Agent 2: RFP Analysis")
        self.agent3 = ComparisonAgent("Agent 3: Requirement Comparison")
        self.agent4 = CommsAgent("Agent 4: Stakeholder Comms")
        self.agent5 = IntelAgent("Agent 5: Competitive Intel")
        self.agent6 = TechnicalAgent("Agent 6: Technical Proposal")
        self.agent7 = CommercialAgent("Agent 7: Commercial Proposal")

    async def execute(self):
        # Phase 1: Discovery
        rfp_doc = await self.agent1.run()

        # Phase 2: Analysis
        analysis_report = await self.agent2.run(rfp_doc)

        # Phase 3: Comparison
        gap_analysis = await self.agent3.run(analysis_report)

        # Parallel Fork: Stakeholder Comms & Competitive Intel
        comms_task = asyncio.create_task(self.agent4.run(analysis_report))
        intel_task = asyncio.create_task(self.agent5.run(rfp_doc.id))
        
        _, intel_report = await asyncio.gather(comms_task, intel_task)

        # Phase 4: Proposal Generation
        tech_proposal = await self.agent6.run(gap_analysis, intel_report)
        comm_proposal = await self.agent7.run(gap_analysis, tech_proposal)

        return {
            "rfp": rfp_doc,
            "analysis": analysis_report,
            "gap": gap_analysis,
            "intel": intel_report,
            "technical": tech_proposal,
            "commercial": comm_proposal
        }

# --- Streamlit UI ---

def main():
    # Header
    st.markdown("# 🤖 RFP Automation System")
    st.markdown("### Automated Request for Proposal Processing with 7 Intelligent Agents")
    
    st.divider()

    # Sidebar
    with st.sidebar:
        st.markdown("## ⚙️ Configuration")
        st.info("This system automates the entire RFP process from discovery to proposal generation.")
        
        run_workflow = st.button("🚀 Start RFP Automation Workflow", use_container_width=True)

    # Main content
    if run_workflow:
        st.markdown("## 📊 Workflow Execution in Progress...")
        
        # Create placeholders for each agent
        agent_placeholders = {}
        progress_placeholder = st.empty()
        
        # Create columns for agent status
        col1, col2, col3 = st.columns(3)
        col4, col5, col6 = st.columns(3)
        col7 = st.columns(1)[0]
        
        cols = [col1, col2, col3, col4, col5, col6, col7]
        agent_names = [
            "Agent 1: Discovery",
            "Agent 2: Analysis",
            "Agent 3: Comparison",
            "Agent 4: Comms",
            "Agent 5: Intel",
            "Agent 6: Technical",
            "Agent 7: Commercial"
        ]
        
        for i, (col, agent_name) in enumerate(zip(cols, agent_names)):
            with col:
                agent_placeholders[i] = st.empty()
        
        # Run the workflow
        try:
            # Apply nest_asyncio for Jupyter compatibility
            try:
                import nest_asyncio
                nest_asyncio.apply()
            except:
                pass
            
            orchestrator = RFPWorkflowOrchestrator()
            results = asyncio.run(orchestrator.execute())
            
            # Update progress
            progress_placeholder.success("✅ Workflow Completed Successfully!")
            
            # Update agent status
            for i in range(7):
                with agent_placeholders[i]:
                    st.markdown(f"✅ {agent_names[i]}")
            
            st.divider()
            
            # Display Results
            st.markdown("## 📋 RFP Details")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown(f"**RFP ID:** {results['rfp'].id}")
                st.markdown(f"**Title:** {results['rfp'].title}")
            with col2:
                st.markdown(f"**Source:** {results['rfp'].source}")
                st.markdown(f"**Date:** {results['rfp'].timestamp.strftime('%Y-%m-%d %H:%M')}")
            
            st.divider()
            
            # Gap Analysis
            st.markdown("## 🔍 Gap Analysis")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Met Requirements", len(results['gap'].met_requirements))
            with col2:
                st.metric("Gaps Identified", len(results['gap'].gaps))
            with col3:
                st.metric("Recommendations", len(results['gap'].recommendations))
            
            with st.expander("📝 View Gap Analysis Details"):
                st.markdown("**Met Requirements:**")
                for req in results['gap'].met_requirements:
                    st.markdown(f"✅ {req}")
                
                st.markdown("**Gaps:**")
                for gap in results['gap'].gaps:
                    st.markdown(f"⚠️ {gap}")
                
                st.markdown("**Recommendations:**")
                for rec in results['gap'].recommendations:
                    st.markdown(f"💡 {rec}")
            
            st.divider()
            
            # Competitive Intelligence
            st.markdown("## 🎯 Competitive Intelligence")
            col1, col2 = st.columns(2)
            with col1:
                st.markdown("**Past Winners:**")
                for winner in results['intel'].past_winners:
                    st.markdown(f"🏆 {winner}")
            with col2:
                st.markdown("**Market Trends:**")
                for trend in results['intel'].market_trends:
                    st.markdown(f"📈 {trend}")
            
            st.divider()
            
            # Proposals
            st.markdown("## 📄 Generated Proposals")
            
            tab1, tab2 = st.tabs(["Technical Proposal", "Commercial Proposal"])
            
            with tab1:
                st.markdown(results['technical'].content)
                st.download_button(
                    label="📥 Download Technical Proposal",
                    data=results['technical'].content,
                    file_name=f"technical_proposal_{results['rfp'].id}.txt",
                    mime="text/plain"
                )
            
            with tab2:
                st.markdown(results['commercial'].content)
                st.download_button(
                    label="📥 Download Commercial Proposal",
                    data=results['commercial'].content,
                    file_name=f"commercial_proposal_{results['rfp'].id}.txt",
                    mime="text/plain"
                )
            
        except Exception as e:
            st.error(f"❌ Error during workflow execution: {str(e)}")
            st.info("Make sure you have installed 'nest_asyncio'. Run: `pip install nest_asyncio`")