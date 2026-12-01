import tkinter as tk
from tkinter import ttk, colorchooser, messagebox
from PIL import Image, ImageDraw, ImageFont

class KartuUcapan:
    def __init__(self, root):
        self.root = root
        self.root.title("Kartu Ucapan Digital")
        self.root.geometry("1000x720")
        self.root.configure(bg="#fff5f8")

        self.warna = "#f8dce8"

        self.templates = {
            "Ulang Tahun": "Happy Birthday!",
            "Terima Kasih": "Thank You!",
            "Wisuda": "Happy Graduation!",
            "Semangat": "You Can Do It!",
            "Ucapan Bebas": "Special Message"
        }

        self.buat_tampilan()
        self.update_preview()

    def buat_tampilan(self):
        tk.Label(  
            self.root,
            text="Kartu Ucapan Digital",
            font=("Arial", 22, "bold"),
            bg="#fff5f8",
            fg="#b66e91"
        ).pack(pady=(20, 5))

        tk.Label(
            self.root,
            text="Buat kartu ucapan untuk seseorang",
            font=("Arial", 11),
            bg="#fff5f8",
            fg="#907985"
        ).pack(pady=(0, 20))

        content = tk.Frame(self.root, bg="#fff5f8")
        content.pack(fill="both", expand=True, padx=25, pady=5)

        #form input
        form = tk.LabelFrame(
            content,
            text="Pengaturan Kartu",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#77586b",
            padx=18,
            pady=15
        )
        form.pack(side="left", fill="y", padx=(0, 20))

        tk.Label(
            form, text="Jenis Ucapan", bg="white"
        ).pack(anchor="w", pady=(5, 5))

        self.template = ttk.Combobox(
            form,
            values=list(self.templates.keys()),
            state="readonly",
            width=27
        )
        self.template.set("Ulang Tahun")
        self.template.pack(fill="x")
        self.template.bind(
            "<<ComboboxSelected>>",
            lambda e: self.update_preview()
        )

        tk.Label(
            form,
            text="Judul Custom (Ucapan Bebas)",
            bg="white"
        ).pack(anchor="w", pady=(12, 5))

        self.entry_judul = tk.Entry(form, width=32)
        self.entry_judul.pack(fill="x")
        self.entry_judul.bind(
            "<KeyRelease>", lambda e: self.update_preview()
        )

        tk.Label(
            form, text="Nama Penerima", bg="white"
        ).pack(anchor="w", pady=(15, 5))

        self.entry_penerima = tk.Entry(form, width=32)
        self.entry_penerima.pack(fill="x")
        self.entry_penerima.bind(
            "<KeyRelease>", lambda e: self.update_preview()
        )

        tk.Label(
            form, text="Nama Pengirim", bg="white"
        ).pack(anchor="w", pady=(15, 5))

        self.entry_pengirim = tk.Entry(form, width=32)
        self.entry_pengirim.pack(fill="x")
        self.entry_pengirim.bind(
            "<KeyRelease>", lambda e: self.update_preview()
        )

        tk.Label(
            form, text="Pesan Ucapan", bg="white"
        ).pack(anchor="w", pady=(15, 5))

        self.text_pesan = tk.Text(
            form, width=32, height=6, wrap="word"
        )
        self.text_pesan.pack(fill="x")
        self.text_pesan.bind(
            "<KeyRelease>", lambda e: self.update_preview()
        )

        tk.Label(
            form, text="Warna Kartu", bg="white"
        ).pack(anchor="w", pady=(15, 5))

        frame_warna = tk.Frame(form, bg="white")
        frame_warna.pack(anchor="w", pady=5)

        pilihan_warna = [
            "#f8dce8", "#dceafa", "#f5e9d5",
            "#e8ddf8", "#dceee3", "#ffffff"
        ]

        for warna in pilihan_warna:
            tk.Button(
                frame_warna,
                bg=warna,
                width=3,
                height=1,
                relief="solid",
                command=lambda w=warna: self.ganti_warna(w)
            ).pack(side="left", padx=4)

        tk.Button(
            form,
            text="Pilih Warna Lain",
            command=self.pilih_warna
        ).pack(fill="x", pady=(8, 5))

        tk.Button(
            form,
            text="Reset",
            command=self.reset,
            bg="#eee5eb",
            fg="#755b6b"
        ).pack(fill="x", pady=(15, 5))

        #preview
        preview_frame = tk.LabelFrame(
            content,
            text="Preview Kartu",
            font=("Arial", 11, "bold"),
            bg="white",
            fg="#77586b",
            padx=20,
            pady=20
        )
        preview_frame.pack(side="left", fill="both", expand=True)

        self.canvas = tk.Canvas(
            preview_frame,
            width=520,
            height=460,
            bg="#fffdfd",
            highlightthickness=0
        )
        self.canvas.pack(pady=10)

        tk.Button(
            preview_frame,
            text="Simpan Kartu PNG",
            command=self.simpan_kartu,
            bg="#bd7f9f",
            fg="white",
            font=("Arial", 11, "bold"),
            relief="flat",
            padx=15,
            pady=10
        ).pack(fill="x", pady=10)

    #preview kartu
    def update_preview(self):
        self.canvas.delete("all")

        penerima = self.entry_penerima.get() or "Nama Penerima"
        pengirim = self.entry_pengirim.get() or "Nama Pengirim"
        pesan = self.text_pesan.get("1.0", "end-1c")

        if not pesan.strip():
            pesan = "Semoga hari-harimu selalu dipenuhi kebahagiaan."

        jenis = self.template.get()
        judul = self.templates[jenis]

        if jenis == "Ucapan Bebas":
            judul = self.entry_judul.get() or "Special Message"

        self.canvas.create_rectangle(
            30, 25, 490, 435,
            fill=self.warna,
            outline="#d9b9ca",
            width=2
        )

        self.canvas.create_rectangle(
            43, 38, 477, 422,
            outline="white",
            width=3
        )

        self.canvas.create_text(
            260, 75,
            text="✿     ✧     ✿",
            font=("Arial", 22),
            fill="#bd7f9f"
        )

        self.canvas.create_text(
            260, 130,
            text=judul,
            font=("Georgia", 24, "bold"),
            fill="#765466",
            width=400
        )

        self.canvas.create_text(
            260, 180,
            text="Untuk:",
            font=("Arial", 12),
            fill="#765466"
        )

        self.canvas.create_text(
            260, 215,
            text=penerima,
            font=("Georgia", 20, "bold"),
            fill="#9c607e",
            width=400
        )

        self.canvas.create_text(
            260, 290,
            text=pesan,
            font=("Arial", 12),
            fill="#765466",
            width=350
        )

        self.canvas.create_text(
            260, 365,
            text="Dengan penuh kasih,",
            font=("Arial", 11, "italic"),
            fill="#765466"
        )

        self.canvas.create_text(
            260, 390,
            text=pengirim,
            font=("Georgia", 14, "bold"),
            fill="#9c607e"
        )

    #warna kartu
    def ganti_warna(self, warna):
        self.warna = warna
        self.update_preview()

    def pilih_warna(self):
        hasil = colorchooser.askcolor(title="Pilih Warna Kartu")

        if hasil[1]:
            self.ganti_warna(hasil[1])

    #simpan kartu
    def simpan_kartu(self):
        try:
            img = Image.new("RGB", (1000, 850), self.warna)
            draw = ImageDraw.Draw(img)

            draw.rectangle(
                (25, 25, 975, 825),
                outline="white",
                width=8
            )

            draw.rectangle(
                (45, 45, 955, 805),
                outline="#d9b9ca",
                width=3
            )

            font_judul = ImageFont.truetype("arial.ttf", 48)
            font_nama = ImageFont.truetype("arial.ttf", 42)
            font_pesan = ImageFont.truetype("arial.ttf", 28)
            font_kecil = ImageFont.truetype("arial.ttf", 24)

            jenis = self.template.get()
            judul = self.templates[jenis]

            if jenis == "Ucapan Bebas":
                judul = self.entry_judul.get() or "Special Message"

            penerima = self.entry_penerima.get() or "Nama Penerima"
            pengirim = self.entry_pengirim.get() or "Nama Pengirim"
            pesan = self.text_pesan.get("1.0", "end-1c")

            if not pesan.strip():
                pesan = "Semoga hari-harimu selalu dipenuhi kebahagiaan."

            draw.text(
                (500, 130), "✿  ✧  ✿",
                fill="#bd7f9f", anchor="mm"
            )

            draw.text(
                (500, 230), judul,
                font=font_judul, fill="#765466", anchor="mm"
            )

            draw.text(
                (500, 300), "Untuk:",
                font=font_kecil, fill="#765466", anchor="mm"
            )

            draw.text(
                (500, 365), penerima,
                font=font_nama, fill="#9c607e", anchor="mm"
            )

            #membuat pesan jadi beberpa baris
            baris = []
            kata = pesan.split()
            teks = ""

            for k in kata:
                percobaan = teks + k + " "

                if draw.textlength(
                    percobaan, font=font_pesan
                ) > 750:
                    baris.append(teks)
                    teks = k + " "
                else:
                    teks = percobaan

            if teks:
                baris.append(teks)

            posisi_y = 470

            for line in baris:
                draw.text(
                    (500, posisi_y),
                    line.strip(),
                    font=font_pesan,
                    fill="#765466",
                    anchor="mm"
                )
                posisi_y += 45

            draw.text(
                (500, 680), "Dengan penuh kasih,",
                font=font_kecil, fill="#765466", anchor="mm"
            )

            draw.text(
                (500, 730), pengirim,
                font=font_nama, fill="#9c607e", anchor="mm"
            )

            draw.text(
                (500, 770), "✧  ✿  ✧",
                fill="#bd7f9f", anchor="mm"
            )
            img.save("kartu_ucapan.png")
            
            messagebox.showinfo(
                "Berhasil",
                "Kartu berhasil disimpan dengan nama kartu_ucapan.png"
            )

        except Exception as e:
            messagebox.showerror(
                "Error", f"Gagal menyimpan kartu:\n{e}"
            )

    #Reset
    def reset(self):
        self.entry_judul.delete(0, tk.END)
        self.entry_penerima.delete(0, tk.END)
        self.entry_pengirim.delete(0, tk.END)
        self.text_pesan.delete("1.0", tk.END)

        self.template.set("Ulang Tahun")
        self.warna = "#f8dce8"

        self.update_preview()


if __name__ == "__main__":
    root = tk.Tk()
    app = KartuUcapan(root)
    root.mainloop()