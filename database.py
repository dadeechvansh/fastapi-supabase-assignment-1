import os
from dotenv import load_dotenv
from supabase import Client, create_client
# Load values from the project-level .env file.
load_dotenv()
# Read Supabase credentials without hardcoding them in Python.

supabase_url = os.getenv("SUPABASE_URL")
supabase_key = os.getenv("SUPABASE_KEY")
# Stop application startup when required configuration is missing.


if not supabase_url or not supabase_key:
    raise RuntimeError("SUPABASE_URL and SUPABASE_KEY are required")

# Create one reusable Supabase client.
# Other Python files can import this variable.

supabase: Client = create_client(supabase_url,supabase_key)

