"""ZIP পাসওয়ার্ড এনক্রিপশনের key।
PRESET_PASSWORD_KEY দেওয়া থাকলে সেটাই, না থাকলে BOT_TOKEN থেকে নিজে তৈরি হয় (কোডে কোনো key লেখা নেই)।
এতে হোস্টিংয়ে শুধু BOT_TOKEN, ADMIN_ID ও GEMINI_API_KEY দিলেই চলে।
সতর্কতা: টোকেন বদলালে (BotFather /revoke) আগে সংরক্ষিত পাসওয়ার্ড আর খোলা যাবে না, তখন /preset_password দিয়ে আবার দিন।"""
import base64
import hashlib
import os


def password_key() -> bytes:
    explicit = (os.getenv("PRESET_PASSWORD_KEY") or "").strip()
    if explicit:
        return explicit.encode()
    token = (os.getenv("BOT_TOKEN") or "").strip()
    if not token:
        raise RuntimeError("BOT_TOKEN সেট করা নেই")
    return base64.urlsafe_b64encode(hashlib.sha256(("preset-pw|" + token).encode()).digest())
