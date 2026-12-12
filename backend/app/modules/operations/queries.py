"""Bounded technical projection. The function applies scope before pagination."""
from sqlalchemy import text

AUDIT_PAGE = text(
    "SELECT id, actor_id, action, resource_type, outcome, request_id, created_at "
    "FROM public.rm_audit_page(:page_size, :start_at) ORDER BY created_at DESC, id DESC"
)
