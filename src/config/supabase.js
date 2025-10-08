import { createClient } from '@supabase/supabase-js'

const supabaseUrl = 'https://eabfirqyygcqklupsdop.supabase.co'
const supabaseAnonKey = 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImVhYmZpcnF5eWdjcWtsdXBzZG9wIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTkwNzk5NjQsImV4cCI6MjA3NDY1NTk2NH0.4uimHQXFeUksiH73ACKl5ajQg_8BdzXMTUqOAvPjNjc'

export const supabase = createClient(supabaseUrl, supabaseAnonKey)
