import os
import asyncio
from telegram import Update
from telegram.ext import Application, MessageHandler, filters, ContextTypes
import yt_dlp

# Masukkan token dari BotFather di sini
TOKEN = '8619121680:AAGvqrZYf6hl_26hRnxw58s9tttC7-EtbMA'

async def download_ogg(url):
    filename = 'audio_out'
    ydl_opts = {
        'format': 'ba',
        'extract_audio': True,
        'audio_format': 'vorbis',
        'audio_quality': '64K',
        'outtmpl': filename,
        'postprocessor_args': ['-ac', '2'],
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'vorbis',
            'preferredquality': '64',
        }],
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    return f"{filename}.ogg"

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    url = update.message.text
    if not url.startswith('http'):
        await update.message.reply_text('Kirim link YouTube yang valid ya!')
        return

    msg = await update.message.reply_text('Sedang memproses audio Ogg 64kbps... tunggu bentar ya!')
    
    try:
        file_path = await download_ogg(url)
        await update.message.reply_audio(audio=open(file_path, 'rb'), title="Audio Ogg 64kbps")
        os.remove(file_path) # Hapus file di server setelah terkirim
        await msg.delete()
    except Exception as e:
        await msg.edit_text(f'Waduh error: {str(e)}')

if __name__ == '__main__':
    app = Application.builder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))
    print("Bot sudah jalan... Coba kirim link di Telegram!")
    app.run_polling()
