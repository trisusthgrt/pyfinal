# Advanced Intelligent Document Processing & Code Generation Interface
# Professional web application for software architecture synthesis

import streamlit as st
import requests
import json
from pathlib import Path
from typing import Dict, Any, Optional
import time

# Configure application settings and styling
st.set_page_config(
    page_title="Intelligent Code Architecture Generator",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# API endpoint configuration
DOCUMENT_PROCESSING_ENDPOINT = "http://localhost:8080/v1/services/documents/process-and-synthesize"
SYSTEM_HEALTH_ENDPOINT = "http://localhost:8080/v1/services/system/health"

class DocumentProcessingInterface:
    """
    Advanced document processing interface providing intelligent analysis
    and technical specification generation capabilities.
    """
    
    SUPPORTED_DOCUMENT_TYPES = ["pdf", "docx", "md", "txt"]
    MAX_FILE_SIZE_MB = 50
    
    @staticmethod
    def render_application_header():
        """Render the main application header with branding and description."""
        st.markdown("""
        # 🚀 Intelligent Code Architecture Generator
        
        **Transform your software requirements into comprehensive technical specifications**
        
        Our advanced AI-powered platform analyzes your documents and generates detailed
        frontend and backend technical specifications, ready for development teams.
        """)
        
        # Add system status indicator
        DocumentProcessingInterface._render_system_status()
    
    @staticmethod
    def _render_system_status():
        """Display real-time system health status."""
        try:
            health_response = requests.get(SYSTEM_HEALTH_ENDPOINT, timeout=5)
            if health_response.status_code == 200:
                health_data = health_response.json()
                st.success(f"✅ System Status: {health_data.get('service_status', 'Unknown')}")
            else:
                st.warning("⚠️ System health check failed")
        except requests.RequestException:
            st.error("❌ Unable to connect to backend services")
    
    @staticmethod
    def render_document_upload_section():
        """Render the intelligent document upload interface."""
        st.markdown("## 📄 Document Analysis & Processing")
        
        # Create upload interface with enhanced features
        col1, col2 = st.columns([2, 1])
        
        with col1:
            uploaded_document = st.file_uploader(
                "Upload your software requirements document",
                type=DocumentProcessingInterface.SUPPORTED_DOCUMENT_TYPES,
                help=f"Supported formats: {', '.join(DocumentProcessingInterface.SUPPORTED_DOCUMENT_TYPES)}. Max size: {DocumentProcessingInterface.MAX_FILE_SIZE_MB}MB"
            )
        
        with col2:
            st.markdown("### 📋 Processing Capabilities")
            st.markdown("""
            - **Multi-format Support**: PDF, DOCX, Markdown, Text
            - **Intelligent Parsing**: Advanced content extraction
            - **AI-Powered Analysis**: Requirements synthesis
            - **Technical Specifications**: Frontend & Backend docs
            """)
        
        return uploaded_document
    
    @staticmethod
    def process_uploaded_document(document_file) -> Optional[Dict[str, Any]]:
        """
        Process uploaded document and generate technical specifications.
        
        Args:
            document_file: Streamlit uploaded file object
            
        Returns:
            Dictionary containing processed specifications or None if failed
        """
        if not document_file:
            return None
        
        # Validate file size
        file_size_mb = len(document_file.getvalue()) / (1024 * 1024)
        if file_size_mb > DocumentProcessingInterface.MAX_FILE_SIZE_MB:
            st.error(f"❌ File size ({file_size_mb:.1f}MB) exceeds maximum limit of {DocumentProcessingInterface.MAX_FILE_SIZE_MB}MB")
            return None
        
        # Process document with progress tracking
        with st.spinner("🔄 Analyzing document and generating technical specifications..."):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                # Simulate processing steps with progress updates
                status_text.text("📖 Extracting document content...")
                progress_bar.progress(25)
                time.sleep(1)
                
                status_text.text("🧠 AI-powered requirement analysis...")
                progress_bar.progress(50)
                
                # Send document for processing
                files = {"uploaded_file": (document_file.name, document_file.getvalue())}
                processing_response = requests.post(
                    DOCUMENT_PROCESSING_ENDPOINT, 
                    files=files,
                    timeout=120  # Extended timeout for AI processing
                )
                
                progress_bar.progress(75)
                status_text.text("📝 Generating technical specifications...")
                time.sleep(1)
                
                progress_bar.progress(100)
                status_text.text("✅ Processing completed successfully!")
                
                if processing_response.status_code == 200:
                    return processing_response.json()
                else:
                    st.error(f"❌ Processing failed: {processing_response.status_code} - {processing_response.text}")
                    return None
                    
            except requests.RequestException as e:
                st.error(f"❌ Network error during processing: {str(e)}")
                return None
            except Exception as e:
                st.error(f"❌ Unexpected error: {str(e)}")
                return None
            finally:
                progress_bar.empty()
                status_text.empty()
    
    @staticmethod
    def render_specification_results(specification_data: Dict[str, Any]):
        """
        Render the generated technical specifications with advanced UI components.
        
        Args:
            specification_data: Dictionary containing frontend and backend specifications
        """
        st.markdown("## 📋 Generated Technical Specifications")
        
        # Extract specification content
        frontend_spec = specification_data.get("frontend_technical_specification", "")
        backend_spec = specification_data.get("backend_technical_specification", "")
        document_metadata = specification_data.get("document_metadata", {})
        
        # Display processing metadata
        if document_metadata:
            st.info(f"✅ Successfully processed: {document_metadata.get('source_filename', 'Unknown')}")
        
        # Create tabbed interface for specifications
        tab1, tab2, tab3 = st.tabs(["🎨 Frontend Specification", "⚙️ Backend Specification", "📊 Analysis Summary"])
        
        with tab1:
            DocumentProcessingInterface._render_frontend_specification(frontend_spec)
        
        with tab2:
            DocumentProcessingInterface._render_backend_specification(backend_spec)
        
        with tab3:
            DocumentProcessingInterface._render_analysis_summary(specification_data)
    
    @staticmethod
    def _render_frontend_specification(frontend_content: str):
        """Render the frontend specification with enhanced formatting."""
        st.markdown("### 🎨 Frontend Technical Specification")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            if frontend_content:
                st.markdown(frontend_content)
            else:
                st.warning("No frontend specification content available")
        
        with col2:
            st.markdown("#### 📥 Download Options")
            if frontend_content:
                st.download_button(
                    label="📄 Download as Markdown",
                    data=frontend_content,
                    file_name="Frontend_Technical_Specification.md",
                    mime="text/markdown",
                    key="frontend_md_download"
                )
                
                # Additional download format (JSON for API integration)
                frontend_json = json.dumps({"specification": frontend_content}, indent=2)
                st.download_button(
                    label="📋 Download as JSON",
                    data=frontend_json,
                    file_name="Frontend_Specification.json",
                    mime="application/json",
                    key="frontend_json_download"
                )
    
    @staticmethod
    def _render_backend_specification(backend_content: str):
        """Render the backend specification with enhanced formatting."""
        st.markdown("### ⚙️ Backend Technical Specification")
        
        col1, col2 = st.columns([3, 1])
        
        with col1:
            if backend_content:
                st.markdown(backend_content)
            else:
                st.warning("No backend specification content available")
        
        with col2:
            st.markdown("#### 📥 Download Options")
            if backend_content:
                st.download_button(
                    label="📄 Download as Markdown",
                    data=backend_content,
                    file_name="Backend_Technical_Specification.md",
                    mime="text/markdown",
                    key="backend_md_download"
                )
                
                # Additional download format (JSON for API integration)
                backend_json = json.dumps({"specification": backend_content}, indent=2)
                st.download_button(
                    label="📋 Download as JSON",
                    data=backend_json,
                    file_name="Backend_Specification.json",
                    mime="application/json",
                    key="backend_json_download"
                )
    
    @staticmethod
    def _render_analysis_summary(specification_data: Dict[str, Any]):
        """Render analysis summary and processing insights."""
        st.markdown("### 📊 Document Analysis Summary")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.metric("Frontend Specification", f"{len(specification_data.get('frontend_technical_specification', ''))} characters")
            st.metric("Backend Specification", f"{len(specification_data.get('backend_technical_specification', ''))} characters")
        
        with col2:
            metadata = specification_data.get("document_metadata", {})
            st.metric("Source Document", metadata.get("source_filename", "Unknown"))
            st.metric("Processing Status", metadata.get("processing_status", "Unknown"))
        
        # Display processing insights
        st.markdown("#### 🔍 Processing Insights")
        st.info("✅ Document successfully analyzed using advanced AI algorithms")
        st.info("✅ Technical specifications generated with enterprise-grade quality")
        st.info("✅ Both frontend and backend architectures comprehensively documented")

def main():
    """Main application entry point with enhanced user interface."""
    # Initialize the document processing interface
    interface = DocumentProcessingInterface()
    
    # Render application header
    interface.render_application_header()
    
    # Render document upload section
    uploaded_document = interface.render_document_upload_section()
    
    # Process document if uploaded
    if uploaded_document is not None:
        processing_result = interface.process_uploaded_document(uploaded_document)
        
        if processing_result:
            # Render specification results
            interface.render_specification_results(processing_result)
    
    # Add footer with additional information
    st.markdown("---")
    st.markdown("""
    ### 🛠️ About This Application
    
    This advanced document processing platform leverages cutting-edge AI technology to transform
    software requirements into comprehensive technical specifications. Built with modern
    technologies and enterprise-grade architecture for professional development teams.
    
    **Features**: Multi-format document support, AI-powered analysis, technical specification generation,
    enterprise-grade quality assurance, and comprehensive documentation output.
    """)

if __name__ == "__main__":
    main()
