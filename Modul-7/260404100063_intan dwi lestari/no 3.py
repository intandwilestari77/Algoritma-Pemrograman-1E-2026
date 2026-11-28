undangan = set()
webinar_a = set()
webinar_b = set()

undangan = set(map(str.strip, input("Daftar undangan (pisah koma): ").split(",")))
webinar_a = set(map(str.strip, input("Peserta Webinar A (pisah koma): ").split(",")))
webinar_b = set(map(str.strip, input("Peserta Webinar B (pisah koma): ").split(",")))

print("Semua peserta:", webinar_a | webinar_b)
print("Hadir di keduanya:", webinar_a & webinar_b)
print("Hanya di salah satu:", webinar_a ^ webinar_b)
print("Undangan tidak hadir:", undangan - (webinar_a | webinar_b))

