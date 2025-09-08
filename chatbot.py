import gradio as gr
import random

def chatbot_response(user_input):
    user_input = user_input.lower()
    greetings = ["Halo! Selamat datang di Toko Buku Online!", "Hai, apa kabar? Siap cari buku?", "Halo, senang bertemu! Mau buku apa?"]
    
    if 'bye' in user_input or 'sampai jumpa' in user_input:
        return "Sampai jumpa! Terima kasih telah berkunjung!"
    elif 'halo' in user_input or 'hai' in user_input:
        return random.choice(greetings)
    elif 'rekomendasi buku' in user_input or 'buku bagus' in user_input:
        books = ["Harry Potter (fantasi)", "Atomic Habits (self-help)", "Sapiens (sejarah)"]
        return "Rekomendasi buku: " + ", ".join(books) + ". Mau detail tentang buku tertentu?"
    elif 'harga' in user_input and 'harry potter' in user_input:
        return "Harga Harry Potter Rp 150.000 - Rp 200.000. Cek situs untuk promo!"
    elif 'harga' in user_input:
        return "Harga buku mulai Rp 50.000 - Rp 500.000. Buku apa yang dicari?"
    elif 'pesan buku' in user_input:
        return "Pesan di situs kami, gunakan kode 'CHATBOT10' untuk diskon 10%!"
    else:
        return "Maaf, saya belum paham. Coba tanya tentang rekomendasi, harga, atau pesan buku."

interface = gr.Interface(fn=chatbot_response, inputs="text", outputs="text", title="Chatbot Toko Buku Online")
interface.launch()