import requests
import time
import telegram
import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup

# 🔑 توكن البوت
BOT_TOKEN = os.environ.get('BOT_TOKEN', "8464928947:AAGm0mQEjZvrE_yA_XsKdKFDGDC8PBG4RAE")
CHANNEL_USERNAME = "ororr1"

def check_subscription(user_id, bot):
    try:
        member = bot.get_chat_member(chat_id=f"@{CHANNEL_USERNAME}", user_id=user_id)
        return member.status in ['member', 'administrator', 'creator']
    except:
        return False

def main():
    try:
        bot = telegram.Bot(token=BOT_TOKEN)
        print("🤖 البوت شغال...")
        print(f"📢 الاشتراك الإجباري في قناة: @{CHANNEL_USERNAME}")
        
        last_update_id = 0
        
        while True:
            try:
                updates = bot.get_updates(offset=last_update_id, timeout=30)
                
                for update in updates:
                    last_update_id = update.update_id + 1
                    
                    if update.message and update.message.text:
                        chat_id = update.message.chat.id
                        user_id = update.message.from_user.id
                        text = update.message.text.strip()
                        
                        is_subscribed = check_subscription(user_id, bot)
                        
                        if not is_subscribed:
                            keyboard = [[InlineKeyboardButton("📢 اشترك في القناة", url=f"https://t.me/{CHANNEL_USERNAME}")]]
                            reply_markup = InlineKeyboardMarkup(keyboard)
                            
                            bot.send_message(
                                chat_id=chat_id,
                                text="⚠️ عذراً، يجب الاشتراك في القناة لاستخدام البوت\n\n👇 اشترك ثم أرسل الرابط مرة أخرى",
                                reply_markup=reply_markup
                            )
                            continue
                        
                        if "tiktok.com" in text:
                            bot.send_message(chat_id=chat_id, text="⏳ جاري التحميل...")
                            
                            try:
                                response = requests.post(
                                    "https://www.tikwm.com/api/",
                                    data={'url': text},
                                    timeout=20,
                                    headers={'User-Agent': 'Mozilla/5.0'}
                                )
                                
                                data = response.json()
                                
                                if data.get("code") == 0:
                                    video_data = data.get("data", {})
                                    video_url = video_data.get("play")
                                    
                                    if video_url:
                                        if not video_url.startswith("http"):
                                            video_url = "https://www.tikwm.com" + video_url
                                        
                                        caption = f"✅ تم التحميل\n📢 قناتي: @{CHANNEL_USERNAME}"
                                        
                                        bot.send_video(
                                            chat_id=chat_id,
                                            video=video_url,
                                            caption=caption
                                        )
                                    else:
                                        bot.send_message(chat_id=chat_id, text="❌ ما لقيت فيديو")
                                else:
                                    bot.send_message(chat_id=chat_id, text="❌ فشل التحميل")
                                    
                            except Exception as e:
                                bot.send_message(chat_id=chat_id, text=f"⚠️ خطأ: {str(e)}")
                        else:
                            bot.send_message(chat_id=chat_id, text="📎 أرسل رابط تيك توك فقط")
                            
            except Exception as e:
                print(f"خطأ: {e}")
                time.sleep(5)
                
    except Exception as e:
        print(f"❌ خطأ: {e}")

if __name__ == "__main__":
    main()
