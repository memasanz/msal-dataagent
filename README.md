# 🤖 Data Agent Playground

A comprehensive Python project demonstrating Azure AI Services integration with MSAL authentication, Streamlit web interface, and Azure AI Agents for data analysis.

## 🌟 Overview

This project provides a complete solution for:
- **Azure authentication** using MSAL (Microsoft Authentication Library)
- **Azure AI Services** token acquisition and usage
- **Streamlit web application** for interactive authentication
- **Azure AI Agents** integration with Fabric data connections
- **Admin consent management** for enterprise applications

## ✨ Features

- 🔐 **MSAL Authentication** - Device code flow for secure authentication
- 🌐 **Streamlit Web App** - User-friendly web interface for authentication
- 🤖 **Azure AI Agents** - Integration with Azure AI Foundry agents
- 📊 **Fabric Data Connection** - Connect to Microsoft Fabric data sources
- 🔧 **Admin Consent Tools** - Diagnostic tools for permission management
- 📝 **Comprehensive Documentation** - Detailed setup and troubleshooting guides

## 🔧 Prerequisites

- **Python 3.8+**
- **Azure subscription** with appropriate permissions
- **Azure AI Foundry project** (for AI agent functionality)
- **Microsoft Fabric workspace** (for data connections)
- **Azure app registration** with proper permissions

## 📦 Installation

1. **Clone the repository:**
```bash
git clone <repository-url>
cd dataagentplayground
```

2. **Create a virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

## ⚙️ Configuration

### Environment Variables

1. **Copy the sample environment file:**
```bash
cp .env.sample .env
```

2. **Edit the `.env` file** with your actual Azure credentials:

```properties
# Authentication variables
TENANT_ID = your-tenant-id
CLIENT_ID = your-client-id
CLIENT_SECRET = your-client-secret  # Optional for public client apps

# Azure AI Project variables
PROJECT_ENDPOINT = "https://your-ai-foundry.services.ai.azure.com/api/projects/YourProject"
AZURE_FABRIC_CONNECTION_ID = "/subscriptions/.../connections/YourConnection"
AZURE_AI_FABRIC_AGENT_NAME = "YourAgentName"
AZURE_OPENAI_CHAT_DEPLOYMENT_NAME = "gpt-4.1"
```

> **⚠️ Security Note:** The `.env` file is automatically excluded from version control via `.gitignore` to protect your credentials. Use `.env.sample` as a template.

## 🚀 Usage

### 1. Jupyter Notebook (Interactive Development)

Run the `test.ipynb` notebook for interactive development and testing:

```bash
jupyter notebook test.ipynb
```

The notebook includes:
- MSAL authentication setup
- Azure AI Services token acquisition
- Azure AI Agent creation and interaction
- Admin consent diagnostic tools

### 2. Streamlit Web Application

Launch the web interface for user-friendly authentication:

```bash
streamlit run streamlit_msal_app.py --server.port 8502
```

Features:
- Device code authentication flow
- Azure AI Services token acquisition
- User-friendly interface for authentication management

## 🔐 Azure App Registration Setup

### Required API Permissions

Your Azure app registration needs the following permissions:

1. **Microsoft Graph:**
   - `User.Read` (delegated)
   - `offline_access`
   - `openid`
   - `profile`
2. **Azure Machine Learning Services - user_impersonation:**


### Admin Consent Configuration

For enterprise applications, admin consent is required for Azure AI Services permissions:

![Admin Consent Configuration](images/AdminContentOnEnterpriseApplication.jpg)
![Admin Consent Configuration](images/Authenication.jpg)

## 📁 Project Structure

```
dataagentplayground/
├── test.ipynb                          # Main notebook with authentication and AI agent examples
├── streamlit_msal_app.py              # Streamlit web application
├── requirements.txt                   # Python dependencies
├── .env                              # Environment variables (excluded from git)
├── .env.sample                       # Sample environment file template
├── .gitignore                        # Git ignore rules
├── README.md                         # This file
└── images/
    ├── AdminContentOnEnterpriseApplication.jpg  # Admin consent screenshot
    └── Authenication.jpg             # Authentication flow screenshot
```

## 🔧 Key Components

- **`test.ipynb`** - Interactive notebook with complete authentication flow and AI agent integration
- **`streamlit_msal_app.py`** - Web application for device code authentication
- **Environment configuration** - Secure credential management
- **Admin consent diagnostics** - Tools to troubleshoot permission issues

## 🐛 Troubleshooting

### Common Issues

#### 1. "Need admin approval" Error
- **Cause:** Azure AI Services scope requires admin consent
- **Solution:** Get admin consent granted or use Azure CLI authentication

#### 2. "No authenticated accounts found"
- **Cause:** MSAL application instance mismatch
- **Solution:** Use the same app instance throughout the session

#### 3. Admin consent button disabled
- **Cause:** Insufficient administrative privileges
- **Solution:** Check role assignments and request proper permissions

#### 4. Token acquisition fails
- **Cause:** Invalid client ID or missing permissions
- **Solution:** Verify app registration configuration and permissions

### Diagnostic Tools

The notebook includes built-in diagnostic tools:
- **Role checker** - Verify your Azure directory roles
- **Permission analyzer** - Check current app permissions
- **Token validator** - Test authentication flow

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

If you encounter issues:

1. **Check the troubleshooting section** above
2. **Run the diagnostic tools** in the notebook
3. **Review Azure app registration** permissions
4. **Verify environment variables** are correctly set
5. **Check Azure service status** if authentication fails

## 🔗 Useful Links

- [Azure App Registrations Documentation](https://docs.microsoft.com/en-us/azure/active-directory/develop/quickstart-register-app)
- [MSAL Python Documentation](https://docs.microsoft.com/en-us/azure/active-directory/develop/msal-python-adal-migration)
- [Azure AI Foundry Documentation](https://docs.microsoft.com/en-us/azure/ai-foundry/)
- [Microsoft Graph API Reference](https://docs.microsoft.com/en-us/graph/api/overview)

---

**Happy coding! 🚀**

*Notes:https://github.com/Azure-Samples/ms-identity-ciam-javascript-tutorial/tree/main/1-Authentication/1-sign-in-react