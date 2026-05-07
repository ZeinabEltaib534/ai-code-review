# Streamlit Frontend with Authorization Support
# Run this file: streamlit run app.py

import streamlit as st
import requests
import json

# Page configuration
st.set_page_config(
    page_title="AI Code Review Assistant",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern Light CSS
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
    
    /* Global Styles */
    * {
        font-family: 'Inter', sans-serif;
    }
    
    /* Clean White/Light Gray Background */
    .stApp {
        background: linear-gradient(135deg, #f5f7fa 0%, #e8ecf1 100%);
    }
    
    /* Main Container - Clean White Card */
    .main .block-container {
        background: #ffffff;
        border-radius: 16px;
        padding: 2rem;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08);
    }
    
    /* Sidebar - Clean White with Blue Accent */
    [data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e0e7ff;
    }
    
    [data-testid="stSidebar"] h1, 
    [data-testid="stSidebar"] h2, 
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] .stMarkdown {
        color: #1e40af !important;
    }
    
    /* Title with Blue Gradient */
    h1 {
        background: linear-gradient(135deg, #3b82f6 0%, #1e40af 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-weight: 800;
        font-size: 2.5rem !important;
    }
    
    /* Subheader Styling */
    .stMarkdown h3 {
        color: #1e40af !important;
        font-weight: 700;
    }
    
    /* Text Area - Clean with Blue Border */
    .stTextArea textarea {
        background: #f8fafc !important;
        color: #1e293b !important;
        border: 2px solid #3b82f6 !important;
        border-radius: 12px !important;
        font-family: 'Courier New', monospace;
        font-size: 14px;
        line-height: 1.6;
        padding: 15px !important;
        transition: all 0.3s ease;
    }
    
    .stTextArea textarea:focus {
        border-color: #1e40af !important;
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1) !important;
        background: #ffffff !important;
    }
    
    /* Buttons - Modern Blue Gradient */
    .stButton > button {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 10px 20px;
        font-weight: 700;
        font-size: 14px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
        transition: all 0.3s ease;
        height: 45px;
        min-width: 100px;
    }
    
    .stButton > button:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%);
        transform: translateY(-2px);
        box-shadow: 0 6px 16px rgba(59, 130, 246, 0.4);
    }
    
    .stButton > button:active {
        transform: translateY(0px);
    }
    
    /* Primary Button - Vibrant Blue */
    .stButton > button[kind="primary"] {
        background: linear-gradient(135deg, #3b82f6 0%, #1d4ed8 100%);
        box-shadow: 0 6px 20px rgba(59, 130, 246, 0.4);
    }
    
    .stButton > button[kind="primary"]:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%);
        box-shadow: 0 8px 24px rgba(59, 130, 246, 0.5);
    }
    
    /* Tabs - Clean Modern Pills */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background: transparent;
        padding: 8px;
    }
    
    .stTabs [data-baseweb="tab"] {
        background: #f1f5f9;
        color: #64748b;
        border: 2px solid transparent;
        border-radius: 10px;
        padding: 12px 24px;
        font-weight: 700;
        transition: all 0.3s ease;
    }
    
    .stTabs [data-baseweb="tab"]:hover {
        background: #e2e8f0;
        color: #3b82f6;
    }
    
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        color: white;
        border-color: #3b82f6;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.3);
    }
    
    /* Select Box - Blue Theme */
    .stSelectbox > div > div {
        background: #ffffff;
        border-radius: 10px;
        border: 2px solid #3b82f6;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stSelectbox > div > div:hover {
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.2);
        border-color: #2563eb;
    }
    
    /* Alert Boxes - Clean Style */
    .stAlert {
        border-radius: 12px;
        border: none;
        box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
    }
    
    /* Code Block - Light Theme */
    .stCodeBlock {
        background: #f8fafc !important;
        border: 2px solid #e2e8f0;
        border-radius: 12px;
    }
    
    /* Metrics - Clean Cards */
    [data-testid="stMetricValue"] {
        font-size: 32px;
        font-weight: 800;
        color: #3b82f6;
    }
    
    [data-testid="metric-container"] {
        background: #f8fafc;
        border: 2px solid #e0e7ff;
        border-radius: 12px;
        padding: 20px;
        transition: all 0.3s ease;
    }
    
    [data-testid="metric-container"]:hover {
        border-color: #3b82f6;
        box-shadow: 0 4px 12px rgba(59, 130, 246, 0.15);
    }
    
    /* Input Fields */
    input {
        border-radius: 10px !important;
        border: 2px solid #cbd5e1 !important;
        background: #ffffff !important;
        padding: 12px !important;
        font-weight: 600 !important;
        transition: all 0.3s ease !important;
    }
    
    input:focus {
        box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.1) !important;
        border-color: #3b82f6 !important;
    }
    
    /* Progress Bar - Blue */
    .stProgress > div > div {
        background: linear-gradient(90deg, #3b82f6, #2563eb);
    }
    
    /* Expander - Clean */
    .streamlit-expanderHeader {
        background: #f8fafc;
        border-radius: 10px;
        border: 2px solid #e2e8f0;
        font-weight: 700;
        color: #1e40af;
        transition: all 0.3s ease;
    }
    
    .streamlit-expanderHeader:hover {
        background: #eff6ff;
        border-color: #3b82f6;
    }
    
    /* Caption/Small Text */
    .stCaption {
        color: #64748b !important;
        font-weight: 600;
    }
    
    /* Scrollbar - Blue Theme */
    ::-webkit-scrollbar {
        width: 10px;
        height: 10px;
    }
    
    ::-webkit-scrollbar-track {
        background: #f1f5f9;
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        border-radius: 10px;
    }
    
    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #2563eb 0%, #1e40af 100%);
    }
    
    /* Loading Spinner - Blue */
    .stSpinner > div {
        border-top-color: #3b82f6 !important;
        border-right-color: #2563eb !important;
    }
    
    /* Footer */
    footer {
        color: #64748b;
        font-weight: 600;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state
if 'analysis_done' not in st.session_state:
    st.session_state.analysis_done = False
if 'review_data' not in st.session_state:
    st.session_state.review_data = None
if 'api_url' not in st.session_state:
    st.session_state.api_url = ""
if 'api_key' not in st.session_state:
    st.session_state.api_key = ""

# Title and description
col_title1, col_title2 = st.columns([3, 1])
with col_title1:
    st.title("🔍 AI Code Review Assistant")
    st.markdown("### Powered by FastAPI & Advanced Language Models")
with col_title2:
    st.image("https://img.icons8.com/fluency/96/000000/code.png", width=80)

st.markdown("---")

# Sidebar for API configuration
with st.sidebar:
    st.header("⚙️ API Configuration")
    
    # API URL Input
    api_url = st.text_input(
        "FastAPI Endpoint URL",
        value=st.session_state.api_url,
        placeholder="https://unexacerbated-entertainedly-messiah.ngrok-free.dev/generate",
        help="Enter the ngrok URL from your FastAPI backend (should end with /generate)"
    )
    
    # API Key Input (with password masking)
    api_key = st.text_input(
        "🔑 API Key (Bearer Token)",
        value=st.session_state.api_key,
        type="password",
        placeholder="secret123",
        help="Enter the API key for authentication"
    )
    
    # Save to session state
    if api_url:
        st.session_state.api_url = api_url
    if api_key:
        st.session_state.api_key = api_key
    
    # Test connection button
    if st.button("🔌 Test Connection", use_container_width=True):
        if not api_url:
            st.warning("⚠️ Please enter API URL first")
        elif not api_key:
            st.warning("⚠️ Please enter API Key first")
        else:
            try:
                # Test with a simple prompt
                headers = {
                    "Authorization": f"Bearer {api_key}",
                    "Content-Type": "application/json"
                }
                test_data = {
                    "prompt": "test",
                    "max_length": 2000
                }
                response = requests.post(api_url, json=test_data, headers=headers, timeout=10)
                
                if response.status_code == 200:
                    st.success("Connection successful! API key is valid.")
                elif response.status_code == 401:
                    st.error("Authentication failed! Check your API key.")
                else:
                    st.error(f"Connection failed! Status: {response.status_code}")
            except Exception as e:
                st.error(f"Error: {str(e)}")
    
    st.markdown("---")
    
    st.markdown("### How to use:")
    st.markdown("""
    **Step 1:** Start FastAPI backend
    ```bash
    python backend.py
    ```
    
    **Step 2:** Copy the ngrok URL
    ```
   https://unexacerbated-entertainedly-messiah.ngrok-free.dev/generate
    ```
    
    **Step 3:** Enter URL and API key above
    
    **Step 4:** Test connection
    
    **Step 5:** Paste your code and analyze!
    """)
    
    st.markdown("---")
    
    st.markdown("### Supported Languages:")
    languages_col1, languages_col2 = st.columns(2)
    with languages_col1:
        st.markdown("✅ C++\n\n✅ Python\n\n✅ Java")
    with languages_col2:
        st.markdown("✅ JavaScript\n\n✅ C#\n\n✅ Go")
    
    st.markdown("---")
    
    st.markdown("### Features:")
    st.markdown("""
    - Bug detection
    - Code quality analysis
    - Improvement suggestions
    - Refactored code
    - Line explanations
    """)
    
    st.markdown("---")
    
    # Security note
    st.info("🔒 Your API key is stored securely in session and never displayed.")

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("📝 Input Code")
    
    # Language selector
    language = st.selectbox(
        "",
        ["C++", "Python", "Java", "JavaScript", "C#", "Go", "TypeScript", "Rust", "Other"],
        help="Select the programming language of your code"
    )
    
    # Code examples
    code_examples = {
        "C++": """#include <iostream>
using namespace std;

int main() {
    int a, b, c;
    char s, q;
    cin >> a >> s >> b >> q >> c;
    
    if(a+b==c || a*b==c || a-b==c) {
        cout << "Yes";
    } else {
        if(s == '+') {
            cout << a+b;
        } else if(s == '-') {
            cout << a-b;
        } else if(s == '*') {
            cout << a*b;
        }
    }
    return 0;
}""",
        "Python": """def calculate(a, b, operation):
    if operation == '+':
        return a + b
    elif operation == '-':
        return a - b
    elif operation == '*':
        return a * b
    else:
        return None

result = calculate(5, 3, '+')
print(result)""",
        "Java": """public class Calculator {
    public static void main(String[] args) {
        int a = 5;
        int b = 3;
        String op = "+";
        
        if(op.equals("+")) {
            System.out.println(a + b);
        }
    }
}"""
    }
    
    # Load example button
    if st.button("📋 Load Example", help=f"Load a sample {language} code"):
        st.session_state.example_code = code_examples.get(language, "")
    
    # Code input
    user_code = st.text_area(
        "Paste your code here:",
        value=st.session_state.get('example_code', ''),
        height=400,
        placeholder=f"// Paste your {language} code here...",
        help="Paste the code you want to analyze"
    )
    
    # Action buttons
    button_col1, button_col2, button_col3 = st.columns([1, 1, 1])
    
    with button_col1:
        analyze_button = st.button(
            "🚀 Analyze Code", 
            type="primary", 
            use_container_width=True,
            help="Send code to AI for analysis"
        )
    
    with button_col2:
        clear_button = st.button(
            "🗑️ Clear", 
            use_container_width=True,
            help="Clear the code input"
        )
    
    with button_col3:
        if st.session_state.analysis_done:
            if st.button("🔄 Reset", use_container_width=True):
                st.session_state.analysis_done = False
                st.session_state.review_data = None
                st.rerun()
    
    # Clear functionality
    if clear_button:
        st.session_state.example_code = ""
        st.rerun()
    
    # Display code stats
    if user_code:
        lines = len(user_code.split('\n'))
        chars = len(user_code)
        st.caption(f"📊 {lines} lines • {chars} characters")

with col2:
    st.subheader("📊 Analysis Results")
    
    # Show results if analysis is done
    if st.session_state.analysis_done and st.session_state.review_data:
        review_data = st.session_state.review_data
        
        # Display results in tabs
        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "📋 Summary", 
            "⚠️ Issues", 
            "📖 Explanation", 
            "💡 Fixes", 
            "✨ Improved Code"
        ])
        
        with tab1:
            st.markdown("#### Code Summary")
            summary = review_data.get("summary", "No summary available")
            st.info(summary)
            
            # Additional metrics
            st.markdown("---")
            col_metric1, col_metric2, col_metric3 = st.columns(3)
            with col_metric1:
                st.metric("Language", language)
            with col_metric2:
                issues = review_data.get("issues", "")
                if isinstance(issues, str):
                    issues_count = len([i for i in issues.split('.') if i.strip()])
                elif isinstance(issues, list):
                    issues_count = len(issues)
                else:
                    issues_count = 1
                st.metric("Issues Found", issues_count)
            with col_metric3:
                st.metric("Status", "✅ Analyzed")
        
        with tab2:
            st.markdown("#### ⚠️ Issues & Problems")
            issues = review_data.get("issues", "No issues found")
            
            if isinstance(issues, list):
                for issue in issues:
                    st.warning(f"• {issue}")
            else:
                st.warning(issues)
            
            # Highlight severity if possible
            issues_str = str(issues).lower()
            if "critical" in issues_str or "severe" in issues_str:
                st.error("🚨 Critical issues detected!")
            elif "warning" in issues_str:
                st.warning("⚠️ Warnings found")
            else:
                st.success("✅ Minor or no issues")
        
        with tab3:
            st.markdown("#### 📖 Line-by-Line Breakdown")
            explanation = review_data.get("line_by_line_explanation", "No explanation available")
            
            # Format explanation as organized list
            st.markdown("---")
            lines = explanation.split('\n')
            for line in lines:
                if line.strip():
                    # Check if it starts with "Line" or "Lines"
                    if line.strip().lower().startswith('line'):
                        st.markdown(f"**{line.strip()}**")
                    else:
                        st.markdown(f"• {line.strip()}")
        
        with tab4:
            st.markdown("#### 💡 Suggested Improvements")
            fixes = review_data.get("suggested_fix", "No suggestions available")
            st.success(fixes)
            
            # Add implementation tips
            st.markdown("---")
            st.markdown("**💭 Implementation Tips:**")
            st.markdown("""
            - Apply fixes one at a time
            - Test after each change
            - Review the improved code in the next tab
            """)
        
        with tab5:
            st.markdown("#### ✨ Refactored Code")
            improved_code = review_data.get("improved_code", "No improved code available")
            
            # Display code with syntax highlighting
            st.code(improved_code, language=language.lower())
            
            # Action buttons for improved code
            col_download, col_copy = st.columns(2)
            
            with col_download:
                # File extension mapping
                extensions = {
                    "C++": "cpp", "Python": "py", "Java": "java",
                    "JavaScript": "js", "C#": "cs", "Go": "go",
                    "TypeScript": "ts", "Rust": "rs"
                }
                ext = extensions.get(language, "txt")
                
                st.download_button(
                    label="📥 Download Code",
                    data=improved_code,
                    file_name=f"improved_code.{ext}",
                    mime="text/plain",
                    use_container_width=True
                )
            
            with col_copy:
                if st.button("📋 Copy to Clipboard", use_container_width=True):
                    st.code(improved_code, language=language.lower())
                    st.success("✅ Code displayed above - copy it manually")
        
    else:
        # Placeholder when no analysis
        st.info("👈 Enter your code and click 'Analyze Code' to see results here")
        
        # Show example results
        with st.expander("👀 See Example Output"):
            st.markdown("""
            After analysis, you'll see:
            - **Summary**: Quick overview of your code
            - **Issues**: Problems and bugs detected
            - **Explanation**: Line-by-line breakdown
            - **Fixes**: Suggestions for improvement
            - **Improved Code**: Refactored version
            """)

# Function to build the code review prompt
def build_code_review_prompt(code):
    """Build the prompt for code review"""
    return f"""
You are a senior software engineer reviewing code. Analyze the code and return a structured JSON.

IMPORTANT RULES:
1. You MUST provide actual improved code in the "improved_code" field
2. DO NOT write "See attached" or "See below" - write the ACTUAL code
3. The improved_code should be complete and ready to compile/run
4. Keep all code formatting and indentation in the improved_code field

Extract the following information and return ONLY JSON in this exact format:

{{
    "summary": "A short summary describing what the code does",
    "issues": "List of problems, bugs, or bad practices in the code",
    "line_by_line_explanation": "Explanation of important/complex lines",
    "suggested_fix": "Suggested solution(s) to fix issues",
    "improved_code": "THE COMPLETE IMPROVED CODE (NOT a reference or placeholder)"
}}

Code to review:
```
{code}
```

Remember: Write the FULL improved code, not a placeholder!
Return ONLY valid JSON, no additional text.
"""

# Function to parse response and extract JSON
def extract_and_parse_response(response_text):
    """Extract JSON from response text with multiple methods"""
    import re
    
    # Method 1: Try direct parsing
    try:
        return json.loads(response_text)
    except:
        pass
    
    # Method 2: Extract from markdown code block
    try:
        json_match = re.search(r'```(?:json)?\s*(\{.*?\})\s*```', response_text, re.DOTALL)
        if json_match:
            return json.loads(json_match.group(1))
    except:
        pass
    
    # Method 3: Find last complete JSON object (most reliable for your case)
    try:
        # Find all { } pairs and try the last one (usually the actual JSON)
        matches = list(re.finditer(r'\{[^{}]*(?:\{[^{}]*\}[^{}]*)*\}', response_text, re.DOTALL))
        if matches:
            # Try from last to first
            for match in reversed(matches):
                try:
                    json_text = match.group(0)
                    return json.loads(json_text)
                except:
                    continue
    except:
        pass
    
    # Method 4: Find JSON between first { and last }
    try:
        start = response_text.find('{')
        end = response_text.rfind('}')
        if start != -1 and end != -1 and end > start:
            json_text = response_text[start:end+1]
            return json.loads(json_text)
    except:
        pass
    
    # Method 5: Clean text and retry
    try:
        # Remove everything before "Return ONLY" or similar phrases
        patterns_to_remove = [
            r'.*?Return ONLY[^{]*',
            r'.*?JSON object[^{]*',
            r'.*?No markdown[^{]*'
        ]
        
        cleaned = response_text
        for pattern in patterns_to_remove:
            cleaned = re.sub(pattern, '', cleaned, flags=re.DOTALL | re.IGNORECASE)
        
        # Now try to find JSON
        start = cleaned.find('{')
        end = cleaned.rfind('}')
        if start != -1 and end != -1:
            json_text = cleaned[start:end+1]
            return json.loads(json_text)
    except:
        pass
    
    return None

# Handle analysis
if analyze_button:
    if not st.session_state.api_url:
        st.error("❌ Please enter the FastAPI endpoint URL in the sidebar!")
    elif not st.session_state.api_key:
        st.error("❌ Please enter your API key in the sidebar!")
    elif not user_code.strip():
        st.error("❌ Please paste some code to analyze!")
    else:
        with st.spinner("🔄 Analyzing your code... This may take 30-60 seconds."):
            progress_bar = st.progress(0)
            status_text = st.empty()
            
            try:
                # Build the prompt
                status_text.text("📝 Building analysis prompt...")
                progress_bar.progress(10)
                
                prompt = build_code_review_prompt(user_code)
                
                # Prepare request
                status_text.text("📤 Sending code to API...")
                progress_bar.progress(25)
                
                headers = {
                    "Authorization": f"Bearer {st.session_state.api_key}",
                    "Content-Type": "application/json"
                }
                
                payload = {
                    "prompt": prompt,
                    "max_length": 2000
                }
                
                # Make API request
                status_text.text("🤖 AI is analyzing your code...")
                progress_bar.progress(50)
                
                response = requests.post(
                    st.session_state.api_url,
                    json=payload,
                    headers=headers,
                    timeout=120
                )
                
                status_text.text("Processing results...")
                progress_bar.progress(75)
                
                if response.status_code == 200:
                    result = response.json()
                    
                    # Extract the generated text
                    generated_text = result.get("response", [""])[0]
                    
                    # Parse the JSON from the response
                    review_data = extract_and_parse_response(generated_text)
                    
                    if review_data:
                        st.session_state.review_data = review_data
                        st.session_state.analysis_done = True
                        
                        progress_bar.progress(100)
                        status_text.text("Analysis complete!")
                        
                        st.success("Code analysis completed successfully!")
                        st.balloons()
                        st.rerun()
                    else:
                        st.error("Failed to parse AI response. The response format was incorrect.")
                        with st.expander("🔍 See raw response"):
                            st.code(generated_text)
                        
                elif response.status_code == 401:
                    st.error("Authentication failed! Please check your API key.")
                else:
                    st.error(f"API Error (Status {response.status_code})")
                    with st.expander("🔍 See error details"):
                        st.code(response.text)
                    
            except requests.exceptions.Timeout:
                st.error("Request timed out. Try with shorter code or check your connection.")
            except requests.exceptions.ConnectionError:
                st.error("🔌 Connection failed. Please verify:")
                st.markdown("""
                - FastAPI backend is running
                - ngrok URL is correct
                - URL ends with `/generate`
                - API key is correct
                """)
            except Exception as e:
                st.error(f"Unexpected error: {str(e)}")
                with st.expander("🔍 See full error"):
                    st.code(str(e))
            finally:
                progress_bar.empty()
                status_text.empty()

# Footer
st.markdown("---")
footer_col1, footer_col2, footer_col3 = st.columns([1, 2, 1])

with footer_col2:
    st.markdown("""
    <div style='text-align: center; color: #64748b;'>
        <p>Made with Streamlit & FastAPI | Powered by AI</p>
        <p style='font-size: 12px;'>AI Code Review Assistant v1.0 | Secured with Bearer Token Auth 🔒</p>
    </div>
    """, unsafe_allow_html=True)