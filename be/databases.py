from supabase import create_client
SUPABASE_URL = "https://rcveyysluatowgqvgbel.supabase.co"
SUPABASE_KEY = "sb_publishable_ThkoKOjqcsf2zGrCpPn_fQ_lCWJFelU"

supabase_c = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)