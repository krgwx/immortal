#!/usr/bin/env python3
import asyncio
import time
from telethon import TelegramClient, events, errors

# ----------------- CONFIG -----------------
API_ID = 27065413
API_HASH = "fd0bec61df8c985830f2aaf804afff99"
PHONE = "+905448566871"
SESSION_NAME = "immortal_session"
target_groups = ['arayis_vakti', 'trarayisiniz', 'kadinarabul', 'turkiyearayis0', 'arayissohbettanisma']
# -----------------------------------------

client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
running = True
last_message_time = time.time()

# ----------------- BOT MESAJ GÖNDER -----------------
async def send_message_safe(client, group, message):
    global last_message_time
    try:
        await client.send_message(group, message)
        last_message_time = time.time()
        return True
    except errors.FloodWaitError as fw:
        wait = int(getattr(fw, "seconds", 60))
        print(f"⏳ FloodWait {wait}s for {group}")
        await asyncio.sleep(wait + 2)
        return False
    except Exception as e:
        print(f"❌ Error sending to {group}: {e}")
        return False

# ----------------- REPLY'YE DM /hello -----------------
@client.on(events.NewMessage(incoming=True))
async def reply_listener(event):
    try:
        if not event.is_reply:
            return
        reply_msg = await event.get_reply_message()
        if reply_msg.sender_id != (await client.get_me()).id:
            return
        # otomatik DM /hello
        sender = await event.get_sender()
        if sender:
            await client.send_message(sender.id, "/hello")
            print(f"📩 Sent /hello DM to {sender.username or sender.id}")
    except Exception as e:
        print("Reply listener error:", e)

# ----------------- ANA BOT DÖNGÜ -----------------
async def bot_cycle():
    global running
    await client.connect()
    if not await client.is_user_authorized():
        await client.start(phone=PHONE)
    print("✅ Bot connected!")

    while running:
        message = '💘 SELAM BEN SALİHA ⭐️\n⭐️ GÖRÜNTÜLÜ ŞOV İÇİN MÜSAİTİM AŞKLARIM 🫦'
        for group in target_groups:
            if not running: break
            success = await send_message_safe(client, group, message)
            if success:
                print(f"✅ Sent to {group}")
            else:
                print(f"🚫 Failed / banned: {group}")
            await asyncio.sleep(2)  # 2 saniye bekleme

        print("🔄 Cycle complete. Waiting 4s for next round...")
        await asyncio.sleep(4)

# ----------------- MAIN -----------------
if __name__ == "__main__":
    try:
        asyncio.run(bot_cycle())
    except KeyboardInterrupt:
        print("🛑 Bot stopped by user.")
