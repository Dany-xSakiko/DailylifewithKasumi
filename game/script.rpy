image a = "images/splash.png"

label splashscreen:
    scene black
    pause 1.0
    show a with fade
    pause 1.0
    hide a with dissolve
    return

# variabel karakter

define e = Character("Kasumi")


# Game dimulai dari sini.

label start:

    # Background di belakang karakter

    show roofv1 with fade
    pause 2.5
    hide roofv1 with dissolve

    scene school_bg

    # musik dan audio lain
    play music "audio/musik/bgmusic.mp3"

    # Karakter dan dialog

    show idle1
    with fade

    # dialog

    play audio "ryota.ogg"
    e "Ryota!! Apakah nanti sepulang sekolah kamu senggang?"

    play audio "senggang.ogg"
    e "Aku ingin jalan – jalan sebentar bersamamu"

    # menu option

    menu:

        "Senggang kok nanti, memangnya mau kemana?":
            jump option1

        "Kayaknya nanti masih sibuk deh":
            jump option2


    return

label option1:
    hide idle1
    show interested1
    play audio "jalan.ogg"
    e "Aku mau jalan – jalan sebentar ke taman"

    menu:

        "Boleh, nanti kita ketemuan sehabis pulang sekolah ya":
            jump option3

    label option3:
        hide interested1
        show happyend
        with vpunch
        play audio "gerbang.ogg"
        e "Baiklah, aku tunggu nanti di depan gerbang"
        hide happyend
        with dissolve
        scene garden
        "Kamu dan Kasumi pergi jalan - jalan ke taman ketika pulang dari sekolah"
        return

label option2:
    hide idle1
    show interested1
    play audio "minggu.ogg"
    e "Kalau hari minggu gimana?"

    menu:

        "Wah kayaknya hari minggu juga masih sibuk kasumi":
            jump option4

        "Sepertinya senggang sih, memangnya mau ke mana?":
            jump option5

    label option4:
        hide interested1
        show angry3
        with hpunch
        e "*marah"
        hide angry3
        "*Kasumi meninggalkanmu"
        "Bro, peka dikit lah"
    jump start

    label option5:
        hide interested1
        show kinda
        play audio "ngajak.ogg"
        e "Aku ingin mengajakmu jalan ke taman"
        hide kinda

        menu:

            "boleh, nanti hari minggu aku senggang kok":
                jump option6

    label option6:
        show happyend
        play audio "alterend.ogg"
        e "baiklah, nanti hari minggu kita ketemuan jam 8 pagi ya"

        menu:

            "Ok sip":
                jump option7

    label option7:
        hide happyend
        with dissolve
        scene garden
        "Akhirnya kamu dan Kasumi memutuskan untuk jalan - jalan ke taman di hari Minggu pagi"
        return

    return



    # This ends the game.

    return
