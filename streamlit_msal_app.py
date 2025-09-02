import streamlit as st
import os
from dotenv import load_dotenv
from msal import PublicClientApplication
import json

# Load environment variables
load_dotenv(override=True)

# Page config
st.set_page_config(
    page_title="MSAL Device Code Auth",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 MSAL Device Code Authentication")
st.markdown("Simple MSAL authentication using device code flow")

# Load credentials
TENANT_ID = os.getenv("TENANT_ID")
CLIENT_ID = os.getenv("CLIENT_ID")
AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"

# Check configuration
if not CLIENT_ID or not TENANT_ID:
    st.error("❌ Missing CLIENT_ID or TENANT_ID in environment variables")
    st.stop()

st.success(f"✅ Configuration loaded - Client ID: {CLIENT_ID[:8]}...")

# Authentication status
if 'access_token' in st.session_state:
    st.success("🎉 **You are authenticated!**")
    user_info = st.session_state.get('user_info', {})
    st.write(f"**User:** {user_info.get('username', 'Unknown')}")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🧪 Test API Call", type="secondary"):
            st.info("✅ Your access token is ready for Microsoft Graph API calls!")
            st.code(f"Authorization: Bearer {st.session_state['access_token'][:20]}...")
    
    with col2:
        if st.button("🤖 Get AI Token", type="secondary"):
            try:
                with st.spinner("Getting Azure AI Services token..."):
                    # Get AI token using the same scope as in your notebook
                    ai_scope = "https://ai.azure.com/.default"
                    
                    # Use the stored app instance from session state
                    if 'msal_app' in st.session_state:
                        public_app = st.session_state['msal_app']
                    else:
                        # Fallback: create new app instance
                        public_app = PublicClientApplication(CLIENT_ID, authority=AUTHORITY)
                    
                    accounts = public_app.get_accounts()
                    
                    if accounts:
                        ai_result = public_app.acquire_token_silent(
                            scopes=[ai_scope],
                            account=accounts[0]
                        )
                        
                        if ai_result and "access_token" in ai_result:
                            st.session_state['ai_token'] = ai_result["access_token"]
                            st.success("🎉 Azure AI Services token acquired!")
                            st.code(f"AI Token: {ai_result['access_token'][:30]}...")
                        else:
                            st.error("❌ Failed to get AI token silently. May need admin consent.")
                    else:
                        st.error("❌ No authenticated accounts found")
                        st.info(f"💡 Found {len(accounts)} accounts in app cache")
            except Exception as e:
                st.error(f"❌ Error getting AI token: {str(e)}")
    
    with col3:
        if st.button("🗑️ Sign Out", type="secondary"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    
    # Display AI token if available
    if 'ai_token' in st.session_state:
        st.markdown("---")
        st.success("🤖 **Azure AI Services Token Ready!**")
        st.code(f"AI Token: {st.session_state['ai_token'][:50]}...")
        st.info("✅ This token can be used for Azure AI Services APIs!")

else:
    st.info("🔓 **Ready to authenticate**")
    
    # Device code authentication
    if st.button("🚀 Authenticate with Device Code", type="primary"):
        try:
            with st.spinner("Starting authentication..."):
                # Create PublicClientApplication
                public_app = PublicClientApplication(
                    CLIENT_ID,
                    authority=AUTHORITY
                )
                
                # Initiate device code flow
                flow = public_app.initiate_device_flow(scopes=["User.Read"])
                
                if "user_code" in flow:
                    st.success("✅ Device code generated!")
                    
                    # Display authentication instructions
                    st.markdown("### 📱 Complete authentication:")
                    
                    col1, col2 = st.columns([1, 1])
                    with col1:
                        st.info(f"**1. Visit:** {flow['verification_uri']}")
                    with col2:
                        st.info(f"**2. Enter code:** `{flow['user_code']}`")
                    
                    st.warning("**3. After completing authentication in your browser, click the button below:**")
                    
                    # Store flow in session state
                    st.session_state['device_flow'] = flow
                    st.session_state['public_app'] = public_app
                    st.session_state['msal_app'] = public_app  # Store for reuse with AI tokens
                    
                else:
                    st.error("❌ Failed to generate device code")
                    
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Complete authentication if flow is active
if 'device_flow' in st.session_state:
    st.markdown("---")
    if st.button("✅ Complete Authentication", type="primary"):
        try:
            with st.spinner("Completing authentication..."):
                result = st.session_state['public_app'].acquire_token_by_device_flow(
                    st.session_state['device_flow']
                )
                
                if result and "access_token" in result:
                    st.success("🎉 Authentication successful!")
                    
                    # Store results
                    st.session_state['access_token'] = result['access_token']
                    st.session_state['user_info'] = result.get('account', {})
                    
                    # Keep the msal_app for future token requests, just clean up the flow
                    del st.session_state['device_flow']
                    del st.session_state['public_app']  # Keep msal_app but remove public_app
                    
                    st.rerun()
                    
                else:
                    st.error(f"❌ Authentication failed: {result.get('error_description', 'Unknown error')}")
                    
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")

# Footer
st.markdown("---")
st.markdown("**💡 Device Code Flow:** Works everywhere - no redirect URI setup needed!")
