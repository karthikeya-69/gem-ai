def load_custom_css():
    return """
    <style>
    html, body, [data-testid="stAppViewContainer"] {
        background: linear-gradient(135deg, #f0fdf4 0%, #e6f4ea 100%) !important;
        color: #0f172a !important;
        font-family: 'Inter', -apple-system, sans-serif;
    }

    [data-testid="stMainBlockContainer"] {
        max-width: 90% !important;
        padding-top: 2rem !important;
        padding-bottom: 7rem !important;
    }

    .brand-container {
        text-align: left;
        padding: 2.2rem;
        margin-bottom: 2rem;
        background: #ffffff;
        border-radius: 16px;
        border: 2px solid #ca8a04;
        box-shadow: 0 4px 20px rgba(202, 138, 4, 0.08);
    }

    .brand-title {
        font-size: 3.2rem;
        font-weight: 800;
        background: linear-gradient(90deg, #065f46 0%, #059669 50%, #ca8a04 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }

    .brand-subtitle {
        color: #475569;
        font-size: 0.9rem;
        font-weight: 600;
        margin-top: 0.4rem;
        text-transform: uppercase;
        letter-spacing: 2px;
    }

    div[data-testid="stFileUploader"] {
        background: #ffffff !important;
        border: 2px dashed #ca8a04 !important;
        border-radius: 50px !important;
        padding: 0.6rem 2rem !important;
        margin-bottom: 1.5rem;
    }

    div[data-testid="stChatMessage"] {
        background-color: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 14px !important;
        margin-bottom: 1.25rem !important;
        padding: 1.25rem !important;
        color: #0f172a !important;
    }

    div[data-testid="stChatInput"] {
        border-radius: 28px !important;
        background-color: #ffffff !important;
        border: 2px solid #ca8a04 !important;
        box-shadow: 0 4px 20px rgba(0, 0, 0, 0.08) !important;
    }

    [data-testid="stSidebar"] {
        background-color: #ffffff !important;
        border-right: 1px solid #cbd5e1 !important;
    }

    [data-testid="stSidebar"] * {
        color: #0f172a !important;
    }
    </style>
    """