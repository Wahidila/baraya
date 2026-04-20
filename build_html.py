#!/usr/bin/env python3
"""Build index.html for PT. Baraya Lima Sodara company profile."""

import os

OUTPUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "index.html")

# ─── HEAD ───────────────────────────────────────────────────────────────────
HEAD = """<!DOCTYPE html>
<html lang="id" class="scroll-smooth">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>PT. Baraya Lima Sodara &mdash; Waste Management &amp; Utilization</title>
  <meta name="description" content="PT. Baraya Lima Sodara adalah mitra strategis pengelolaan limbah terintegrasi di Bandung. Layanan pengangkutan, treatment, dan pembuangan limbah Non-B3 untuk mall, hotel, dan industri.">
  <meta name="keywords" content="waste management, pengelolaan limbah, limbah non-B3, Bandung, Cimahi, RDF, BSF farming, material recovery">
  <meta property="og:title" content="PT. Baraya Lima Sodara &mdash; Waste Management &amp; Utilization">
  <meta property="og:description" content="Mitra strategis pengelolaan limbah terintegrasi dan bertanggung jawab di Bandung Raya.">
  <meta property="og:image" content="LOGO - PT. BARAYA LIMA SODARA (BARU).png">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://barayalimasodara.com/">
  <link rel="canonical" href="https://barayalimasodara.com/">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Open+Sans:wght@300;400;500;600;700&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <link href="https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.css" rel="stylesheet">
  <script src="https://cdn.tailwindcss.com"></script>
  <script>
    tailwind.config = {
      theme: {
        extend: {
          colors: {
            baraya: {
              50:'#f0fbe8',100:'#ddf5cc',200:'#bceb9e',300:'#93dc66',
              400:'#6daf30',500:'#58af2c',600:'#3f8a1e',700:'#326c1a',
              800:'#2b5619',900:'#006738',950:'#003d21',
            },
          },
          fontFamily: {
            heading: ['Poppins','sans-serif'],
            body: ['Open Sans','sans-serif'],
          },
        },
      },
    }
  </script>
  <script defer src="https://cdn.jsdelivr.net/npm/@alpinejs/intersect@3.14.9/dist/cdn.min.js"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/alpinejs@3.14.9/dist/cdn.min.js"></script>
  <style>
    [x-cloak]{display:none!important}
    @keyframes marquee{0%{transform:translateX(0)}100%{transform:translateX(-50%)}}
    .animate-marquee{animation:marquee 35s linear infinite}
    .animate-marquee:hover{animation-play-state:paused}
    @media(prefers-reduced-motion:reduce){
      *,*::before,*::after{animation-duration:.01ms!important;animation-iteration-count:1!important;transition-duration:.01ms!important;scroll-behavior:auto!important}
      [data-aos]{opacity:1!important;transform:none!important;transition:none!important}
    }
    .hero-pattern{background-image:url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.03'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E")}
    ::-webkit-scrollbar{width:8px}::-webkit-scrollbar-track{background:#f1f5f9}::-webkit-scrollbar-thumb{background:#006738;border-radius:4px}::-webkit-scrollbar-thumb:hover{background:#58af2c}
  </style>
</head>
<body class="font-body text-slate-600 bg-white antialiased">
  <a href="#main" class="sr-only focus:not-sr-only focus:absolute focus:top-4 focus:left-4 focus:z-[100] focus:bg-baraya-500 focus:text-white focus:px-4 focus:py-2 focus:rounded-lg">Langsung ke konten utama</a>
"""

# ─── NAVBAR ─────────────────────────────────────────────────────────────────
NAVBAR = """
  <!-- ===== [1] NAVBAR ===== -->
  <header x-data="{ scrolled: false, mobileOpen: false }" @scroll.window="scrolled = window.scrollY > 20"
    class="fixed top-0 left-0 right-0 z-50 bg-white border-b border-slate-200 transition-shadow duration-300"
    :class="scrolled && 'shadow-sm'">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="flex items-center justify-between h-16 md:h-20">
        <a href="#hero" class="flex-shrink-0">
          <img src="LOGO - PT. BARAYA LIMA SODARA (BARU).png" alt="PT. Baraya Lima Sodara" class="h-10 md:h-12 w-auto" width="48" height="48">
        </a>
        <nav class="hidden lg:flex items-center gap-1" aria-label="Navigasi utama">
          <a href="#about" class="px-3 py-2 text-slate-600 hover:text-baraya-500 font-body font-medium text-sm rounded-md hover:bg-baraya-50 transition-colors duration-200">Tentang</a>
          <a href="#services" class="px-3 py-2 text-slate-600 hover:text-baraya-500 font-body font-medium text-sm rounded-md hover:bg-baraya-50 transition-colors duration-200">Layanan</a>
          <a href="#why-us" class="px-3 py-2 text-slate-600 hover:text-baraya-500 font-body font-medium text-sm rounded-md hover:bg-baraya-50 transition-colors duration-200">Keunggulan</a>
          <a href="#clients" class="px-3 py-2 text-slate-600 hover:text-baraya-500 font-body font-medium text-sm rounded-md hover:bg-baraya-50 transition-colors duration-200">Klien</a>
          <a href="#certifications" class="px-3 py-2 text-slate-600 hover:text-baraya-500 font-body font-medium text-sm rounded-md hover:bg-baraya-50 transition-colors duration-200">Sertifikasi</a>
          <a href="#partners" class="px-3 py-2 text-slate-600 hover:text-baraya-500 font-body font-medium text-sm rounded-md hover:bg-baraya-50 transition-colors duration-200">Mitra</a>
        </nav>
        <div class="hidden lg:block">
          <a href="#contact" class="inline-flex items-center gap-2 px-5 py-2.5 bg-baraya-500 hover:bg-baraya-600 text-white font-heading font-semibold text-sm rounded-lg hover:shadow-sm transform hover:-translate-y-0.5 transition-all duration-300">
            Hubungi Kami
            <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 12h14m-7-7 7 7-7 7"/></svg>
          </a>
        </div>
        <button class="lg:hidden p-2 rounded-md text-slate-600 hover:bg-slate-100" @click="mobileOpen = !mobileOpen" :aria-expanded="mobileOpen" aria-label="Toggle menu">
          <svg x-show="!mobileOpen" class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 6h16M4 12h16M4 18h16"/></svg>
          <svg x-show="mobileOpen" x-cloak class="w-6 h-6" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18 18 6M6 6l12 12"/></svg>
        </button>
      </div>
    </div>
    <div x-show="mobileOpen" x-cloak x-transition:enter="transition ease-out duration-200" x-transition:enter-start="opacity-0 -translate-y-2" x-transition:enter-end="opacity-100 translate-y-0" x-transition:leave="transition ease-in duration-150" x-transition:leave-start="opacity-100" x-transition:leave-end="opacity-0 -translate-y-2" @keydown.escape.window="mobileOpen = false" class="lg:hidden bg-white border-t border-slate-100 px-4 py-4 space-y-1">
      <a href="#about" @click="mobileOpen=false" class="block px-4 py-3 text-slate-700 hover:text-baraya-500 hover:bg-baraya-50 rounded-lg font-medium text-sm">Tentang Kami</a>
      <a href="#services" @click="mobileOpen=false" class="block px-4 py-3 text-slate-700 hover:text-baraya-500 hover:bg-baraya-50 rounded-lg font-medium text-sm">Layanan</a>
      <a href="#why-us" @click="mobileOpen=false" class="block px-4 py-3 text-slate-700 hover:text-baraya-500 hover:bg-baraya-50 rounded-lg font-medium text-sm">Keunggulan</a>
      <a href="#clients" @click="mobileOpen=false" class="block px-4 py-3 text-slate-700 hover:text-baraya-500 hover:bg-baraya-50 rounded-lg font-medium text-sm">Klien</a>
      <a href="#certifications" @click="mobileOpen=false" class="block px-4 py-3 text-slate-700 hover:text-baraya-500 hover:bg-baraya-50 rounded-lg font-medium text-sm">Sertifikasi</a>
      <a href="#partners" @click="mobileOpen=false" class="block px-4 py-3 text-slate-700 hover:text-baraya-500 hover:bg-baraya-50 rounded-lg font-medium text-sm">Mitra</a>
      <div class="pt-2"><a href="#contact" @click="mobileOpen=false" class="block w-full text-center px-4 py-3 bg-baraya-500 hover:bg-baraya-600 text-white font-heading font-semibold text-sm rounded-lg">Hubungi Kami</a></div>
    </div>
  </header>
"""

# ─── HERO ───────────────────────────────────────────────────────────────────
COUNTER_JS = 'x-intersect:enter.once="let s=performance.now(),d=2000,t=$el.dataset.target;(function step(n){let p=Math.min((n-s)/d,1);$data.current=Math.floor(p*t);if(p<1)requestAnimationFrame(step)})(performance.now())"'

HERO = f"""
  <main id="main">
  <!-- ===== [2] HERO ===== -->
  <section id="hero" class="relative min-h-screen flex items-center justify-center overflow-hidden" style="background:linear-gradient(135deg,#006738 0%,#004d2a 40%,#0f172a 100%)">
    <div class="absolute inset-0 hero-pattern" aria-hidden="true"></div>
    <div class="absolute -top-40 -right-40 w-96 h-96 bg-baraya-500/10 rounded-full" aria-hidden="true"></div>
    <div class="absolute -bottom-20 -left-20 w-72 h-72 bg-baraya-400/5 rounded-full" aria-hidden="true"></div>
    <div class="relative z-10 max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 pt-24 pb-16 text-center">
      <div data-aos="fade-down" data-aos-duration="600">
        <span class="inline-flex items-center gap-2 px-4 py-1.5 bg-white/10 border border-white/15 rounded-full text-baraya-300 font-body text-xs font-semibold uppercase tracking-wider mb-6">
          <svg class="w-4 h-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 0 0 4.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 0 1-15.357-2m15.357 2H15"/></svg>
          Waste Management &amp; Utilization
        </span>
      </div>
      <h1 data-aos="fade-up" data-aos-duration="800" data-aos-delay="100" class="font-heading text-4xl sm:text-5xl md:text-6xl lg:text-7xl font-extrabold tracking-tight text-white mb-6 leading-[1.1]">
        PT. BARAYA<br class="hidden sm:block"> LIMA SODARA
      </h1>
      <p data-aos="fade-up" data-aos-duration="800" data-aos-delay="200" class="font-body text-base sm:text-lg md:text-xl text-slate-300 max-w-3xl mx-auto mb-10 leading-relaxed">
        Mitra strategis dalam pengelolaan limbah terintegrasi dan bertanggung jawab untuk transportasi, pengolahan, dan pembuangan limbah Non-B3.
      </p>
      <div data-aos="fade-up" data-aos-duration="800" data-aos-delay="300" class="flex flex-col sm:flex-row items-center justify-center gap-4 mb-16">
        <a href="#contact" class="inline-flex items-center gap-2 px-8 py-4 bg-baraya-500 hover:bg-baraya-600 text-white font-heading font-semibold text-base rounded-lg hover:shadow-sm transform hover:-translate-y-0.5 transition-all duration-300">
          Hubungi Kami <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M5 12h14m-7-7 7 7-7 7"/></svg>
        </a>
        <a href="#about" class="inline-flex items-center gap-2 px-8 py-4 bg-transparent hover:bg-white/10 text-white font-heading font-semibold text-base border-2 border-white/30 hover:border-white/60 rounded-lg transition-all duration-300">
          Pelajari Lebih Lanjut
        </a>
      </div>
      <div data-aos="fade-up" data-aos-duration="800" data-aos-delay="400" class="grid grid-cols-1 sm:grid-cols-3 gap-6 max-w-2xl mx-auto">
        <div class="bg-white/10 border border-white/15 rounded-lg px-6 py-5 text-center" x-data="{{current:0}}" data-target="17" {COUNTER_JS}>
          <div class="font-heading font-extrabold text-4xl md:text-5xl text-white"><span x-text="current">0</span><span class="text-baraya-400">+</span></div>
          <p class="font-body text-sm text-slate-300 mt-1">Klien Aktif</p>
        </div>
        <div class="bg-white/10 border border-white/15 rounded-lg px-6 py-5 text-center" x-data="{{current:0}}" data-target="7" {COUNTER_JS}>
          <div class="font-heading font-extrabold text-4xl md:text-5xl text-white"><span x-text="current">0</span><span class="text-baraya-400">+</span></div>
          <p class="font-body text-sm text-slate-300 mt-1">Tahun Pengalaman</p>
        </div>
        <div class="bg-white/10 border border-white/15 rounded-lg px-6 py-5 text-center" x-data="{{current:0}}" data-target="15" {COUNTER_JS}>
          <div class="font-heading font-extrabold text-4xl md:text-5xl text-white"><span x-text="current">0</span><span class="text-baraya-400">+</span></div>
          <p class="font-body text-sm text-slate-300 mt-1">Sertifikasi &amp; Izin</p>
        </div>
      </div>
      <div class="absolute bottom-8 left-1/2 -translate-x-1/2 animate-bounce" aria-hidden="true">
        <svg class="w-6 h-6 text-white/40" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="m6 9 6 6 6-6"/></svg>
      </div>
    </div>
  </section>
"""

# ─── ABOUT ──────────────────────────────────────────────────────────────────
ABOUT = """
  <!-- ===== [3] ABOUT US ===== -->
  <section id="about" class="bg-white py-20 md:py-28">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4">Tentang Kami</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">Mitra Strategis Pengelolaan Limbah</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-600 leading-relaxed">Didirikan di Cimahi pada tahun 2022, kami hadir untuk memberikan solusi pengelolaan limbah yang terintegrasi dan bertanggung jawab.</p>
      </div>
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-10 lg:gap-16 items-start">
        <div class="lg:col-span-7 space-y-5" data-aos="fade-right" data-aos-duration="700">
          <p class="font-body text-[15px] md:text-base text-slate-600 leading-relaxed">Didirikan di Cimahi pada tahun 2022, PT. Baraya Lima Sodara hadir sebagai mitra strategis dalam pengelolaan limbah. Kami adalah perusahaan yang sepenuhnya berdedikasi untuk menyediakan solusi terintegrasi dan bertanggung jawab untuk transportasi, pengolahan, dan pembuangan limbah Non-Berbahaya (Non-B3). Kami tidak hanya membuang &mdash; kami menciptakan nilai melalui sistem pemilahan presisi.</p>
          <p class="font-body text-[15px] md:text-base text-slate-600 leading-relaxed">PT. Baraya Lima Sodara mengekstrak material bernilai ekonomi untuk diintegrasikan kembali ke rantai pasok industri. Fokus inovatif kami meliputi <strong class="text-slate-800">Konversi Energi (Refuse-Derived Fuel)</strong> dan <strong class="text-slate-800">Sirkularitas Biologis (budidaya Black Soldier Fly/Maggot)</strong>. Setiap limbah yang kami proses adalah kontribusi nyata untuk mengurangi volume residu di TPA, sekaligus meminimalkan jejak karbon aktivitas operasional mitra kami.</p>
          <p class="font-body text-[15px] md:text-base text-slate-600 leading-relaxed">Saat ini, PT. Baraya Lima Sodara telah menjalin kolaborasi strategis dengan berbagai sektor bergengsi di Bandung, termasuk pusat perbelanjaan terkemuka dan industri perhotelan ternama. Pengalaman ini membuktikan bahwa layanan kami secara konsisten memenuhi standar operasional yang ketat dengan mengutamakan kebersihan dan kepatuhan regulasi.</p>
        </div>
        <div class="lg:col-span-5 space-y-4" data-aos="fade-left" data-aos-duration="700" data-aos-delay="200">
          <div class="bg-white rounded-lg p-5 border border-slate-200 flex items-start gap-4">
            <div class="w-12 h-12 rounded-lg bg-baraya-50 flex items-center justify-center flex-shrink-0">
              <svg class="w-6 h-6 text-baraya-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>
            </div>
            <div><h4 class="font-heading font-semibold text-base text-slate-900">Didirikan 9 Agustus 2022</h4><p class="font-body text-sm text-slate-500 mt-0.5">Cimahi, Jawa Barat, Indonesia</p></div>
          </div>
          <div class="bg-white rounded-lg p-5 border border-slate-200 flex items-start gap-4">
            <div class="w-12 h-12 rounded-lg bg-baraya-50 flex items-center justify-center flex-shrink-0">
              <svg class="w-6 h-6 text-baraya-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 0 0 4.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 0 1-15.357-2m15.357 2H15"/></svg>
            </div>
            <div><h4 class="font-heading font-semibold text-base text-slate-900">Konversi Energi &amp; BSF Farming</h4><p class="font-body text-sm text-slate-500 mt-0.5">Refuse-Derived Fuel &amp; budidaya Black Soldier Fly</p></div>
          </div>
          <div class="bg-white rounded-lg p-5 border border-slate-200 flex items-start gap-4">
            <div class="w-12 h-12 rounded-lg bg-baraya-50 flex items-center justify-center flex-shrink-0">
              <svg class="w-6 h-6 text-baraya-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M19 21V5a2 2 0 0 0-2-2H7a2 2 0 0 0-2 2v16m14 0H5m14 0h2m-16 0H3"/><path d="M9 7h1m-1 4h1m4-4h1m-1 4h1"/></svg>
            </div>
            <div><h4 class="font-heading font-semibold text-base text-slate-900">Melayani Mall &amp; Hotel Premium</h4><p class="font-body text-sm text-slate-500 mt-0.5">Paris Van Java, Pullman, Paskal Hyper Square, dan lainnya</p></div>
          </div>
        </div>
      </div>
    </div>
  </section>
"""

# ─── SERVICES ───────────────────────────────────────────────────────────────
SVC_CARD = '<div data-aos="fade-up" data-aos-delay="{delay}" class="group bg-white rounded-lg p-6 md:p-8 border border-slate-200 hover:border-baraya-200 hover:shadow-sm transform hover:-translate-y-0.5 transition-all duration-300"><div class="w-14 h-14 rounded-lg bg-baraya-50 group-hover:bg-baraya-500 flex items-center justify-center transition-colors duration-300"><svg class="w-7 h-7 text-baraya-500 group-hover:text-white transition-colors duration-300" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></div><h4 class="font-heading font-semibold text-lg text-slate-900 mt-5 mb-2">{title}</h4><p class="font-body text-sm text-slate-600 leading-relaxed">{desc}</p></div>'

SERVICES_DATA = [
    (0, '<path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/>', "Pengangkutan Limbah", "Transportasi limbah B3 dan Non-B3 dengan armada berlisensi dan terjadwal untuk memastikan ketepatan waktu dan keamanan."),
    (100, '<path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 0 0 4.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 0 1-15.357-2m15.357 2H15"/>', "Treatment &amp; Pemrosesan", "Pengolahan dan pembuangan limbah non-B3 secara terintegrasi dan bertanggung jawab sesuai regulasi lingkungan."),
    (200, '<path d="M11 20A7 7 0 0 1 9.8 6.9C15.5 4.9 17 3.5 17 3.5s1.5 2.5 2.8 6.4A7 7 0 0 1 11 20z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/>', "Konversi Energi (RDF)", "Mengubah limbah menjadi Refuse-Derived Fuel untuk sumber energi alternatif yang ramah lingkungan."),
    (0, '<path d="m8 2 1.88 1.88M14.12 3.88 16 2"/><path d="M9 7.13v-1a3.003 3.003 0 1 1 6 0v1"/><path d="M12 20c-3.3 0-6-2.7-6-6v-3a4 4 0 0 1 4-4h4a4 4 0 0 1 4 4v3c0 3.3-2.7 6-6 6"/><path d="M12 20v-9"/><path d="M6.53 9C4.6 8.8 3 7.1 3 5"/><path d="M6 13H2"/><path d="M3 21c0-2.1 1.7-3.9 3.8-4"/><path d="M20.97 5c0 2.1-1.6 3.8-3.5 4"/><path d="M22 13h-4"/><path d="M17.2 17c2.1.1 3.8 1.9 3.8 4"/>', "BSF / Maggot Farming", "Sirkularitas biologis melalui budidaya Black Soldier Fly untuk pengolahan limbah organik secara alami."),
    (100, '<path d="M21 8V5a2 2 0 0 0-2-2H5a2 2 0 0 0-2 2v3"/><path d="M21 16v3a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-3"/><path d="M4 12H2"/><path d="M10 12H8"/><path d="M16 12h-2"/><path d="M22 12h-2"/>', "Material Recovery", "Pemulihan material logam dan non-logam bernilai ekonomi dari limbah untuk rantai pasok industri."),
    (200, '<rect x="3" y="3" width="18" height="18" rx="2"/><path d="m9 12 2 2 4-4"/>', "Konsultasi Teknis", "Konsultasi keinsinyuran dan teknis untuk sistem pengelolaan limbah dan remediasi lingkungan."),
]

SERVICES = """
  <!-- ===== [4] SERVICES ===== -->
  <section id="services" class="bg-slate-50 py-20 md:py-28">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4">Layanan Kami</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">Solusi Pengelolaan Limbah Terintegrasi</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-600 leading-relaxed">Dari pengangkutan hingga konversi energi, kami menyediakan layanan end-to-end untuk kebutuhan pengelolaan limbah Anda.</p>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
""" + "\n".join(SVC_CARD.format(delay=d, icon=i, title=t, desc=de) for d, i, t, de in SERVICES_DATA) + """
      </div>
    </div>
  </section>
"""

# ─── WHY CHOOSE US ──────────────────────────────────────────────────────────
WHY_US = """
  <!-- ===== [5] WHY CHOOSE US ===== -->
  <section id="why-us" class="bg-white py-20 md:py-28">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4">Keunggulan Kami</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">Mengapa Memilih Kami?</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-600 leading-relaxed">Tiga pilar utama yang menjadikan kami mitra pengelolaan limbah terpercaya di Bandung Raya.</p>
      </div>
      <div class="grid grid-cols-1 lg:grid-cols-3 gap-8">
        <div data-aos="fade-up" data-aos-delay="0" class="bg-white rounded-lg p-8 md:p-10 border border-slate-200 border-l-4 border-l-baraya-500 hover:border-baraya-200 hover:shadow-sm transition-all duration-300">
          <div class="w-14 h-14 rounded-lg bg-baraya-50 flex items-center justify-center mb-5"><svg class="w-7 h-7 text-baraya-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg></div>
          <h4 class="font-heading font-semibold text-xl text-slate-900 mb-3">Integritas &amp; Kredibilitas Tinggi</h4>
          <p class="font-body text-sm text-slate-600 leading-relaxed">Pengalaman luas kami melayani pusat perbelanjaan dan hotel mewah di seluruh Bandung Raya adalah bukti kemampuan kami dalam mengelola limbah bervolume tinggi dengan fluktuasi dinamis. Kecepatan, ketepatan waktu, dan kebersihan operasional adalah standar non-negosiasi.</p>
        </div>
        <div data-aos="fade-up" data-aos-delay="150" class="bg-white rounded-lg p-8 md:p-10 border border-slate-200 border-l-4 border-l-baraya-500 hover:border-baraya-200 hover:shadow-sm transition-all duration-300">
          <div class="w-14 h-14 rounded-lg bg-baraya-50 flex items-center justify-center mb-5"><svg class="w-7 h-7 text-baraya-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><circle cx="12" cy="12" r="3"/><path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1-2.83 2.83l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-4 0v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83-2.83l.06-.06A1.65 1.65 0 0 0 4.68 15a1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1 0-4h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 2.83-2.83l.06.06A1.65 1.65 0 0 0 9 4.68a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 4 0v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 2.83l-.06.06A1.65 1.65 0 0 0 19.4 9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 0 4h-.09a1.65 1.65 0 0 0-1.51 1z"/></svg></div>
          <h4 class="font-heading font-semibold text-xl text-slate-900 mb-3">Kapabilitas Terintegrasi</h4>
          <p class="font-body text-sm text-slate-600 leading-relaxed">Melalui sistem konversi limbah terintegrasi kami, kami memastikan limbah institusi Anda diproses secara bertanggung jawab. Bermitra dengan kami berarti mengambil langkah tegas untuk mendukung kebijakan Zero Waste dan meningkatkan Sustainability Report perusahaan Anda.</p>
        </div>
        <div data-aos="fade-up" data-aos-delay="300" class="bg-white rounded-lg p-8 md:p-10 border border-slate-200 border-l-4 border-l-baraya-500 hover:border-baraya-200 hover:shadow-sm transition-all duration-300">
          <div class="w-14 h-14 rounded-lg bg-baraya-50 flex items-center justify-center mb-5"><svg class="w-7 h-7 text-baraya-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><circle cx="12" cy="8" r="6"/><path d="M15.477 12.89 17 22l-5-3-5 3 1.523-9.11"/></svg></div>
          <h4 class="font-heading font-semibold text-xl text-slate-900 mb-3">Reputasi &amp; Keandalan</h4>
          <p class="font-body text-sm text-slate-600 leading-relaxed">PT. Baraya Lima Sodara menjamin bahwa semua proses pengelolaan limbah dilaksanakan sesuai dengan regulasi lingkungan yang berlaku. Kami memberikan ketenangan pikiran bagi manajemen melalui pelaporan yang transparan dan akuntabel.</p>
        </div>
      </div>
    </div>
  </section>
"""

# ─── CLIENTS ────────────────────────────────────────────────────────────────
CLIENT_NAMES = ["Paris Van Java Mall","Pullman Bandung Grand Central","Paskal Hyper Square","Fave Hotel","Patra Bandung Hotel","Gastro Market Bandung","The Kings Shopping Centre","Metro Indah Mall","Summarecon Bandung","Paskal 23","Supermarket Setiabudhi"]
MARQUEE_ITEM = '<span class="inline-flex items-center gap-2 mx-4 px-5 py-2.5 bg-white border border-slate-200 rounded-lg text-slate-700 font-body text-sm font-medium whitespace-nowrap">{name}</span>'
MARQUEE_HTML = "".join(MARQUEE_ITEM.format(name=n) for n in CLIENT_NAMES) * 2

CLIENT_ROWS_DATA = [
    (1,"PT. Bintang Bangun Mandiri","Paris Van Java Mall","2018 - Present","Waste Management"),
    (2,"PT. Gema Indah Nusantara","Fave Hotel","2023 - Present","Waste Management"),
    (3,"PT. Citra Buana Prasida, Tbk.","Paskal Hyper Square","2023 - Present","Waste Management"),
    (4,"PT. Tritunggal Lestari Makmur","Gastro Market Bandung","2023 - Present","Waste Management"),
    (5,"PT. Patra Jasa","Patra Bandung Hotel","2023 - Present","Waste Management"),
    (6,"PT. Mitra Perdana Nuansa","Paskal 23","2024 - Present","Waste Management"),
    (7,"PT. Daleh Mukti","The Kings Shopping Centre","2024 - Present","Waste Management"),
    (8,"PT. Tritunggal Lestari","Pullman Bandung Grand Central","2025 - Present","Waste Management"),
    (9,"PT. Metroperdana Trade Centre","Metro Indah Mall","2025 - Present","Waste Management"),
    (10,"PT. Bandung Tatanan Kota","Kawasan Summarecon Bandung","2025 - Present","Waste Management"),
]
HIDDEN_ROWS_DATA = [
    (11,"PT. Setiabudhi Jaya Abadi","Supermarket Setiabudhi","2025 - Present","Waste Management"),
    (12,"PT. Setiabudhi Jaya Abadi","Supermarket Summarecon","2025 - Present","Waste Management"),
    (13,"PT. Bade Makmur Jaya","&mdash;","2025 - Present","General Trading"),
    (14,"PT. Berkah Teknik Sentosa","&mdash;","2025 - Present","General Trading"),
    (15,"PT. Gaia Kencana","Hotel Gaia Bandung","2024 - 2025","Waste Management"),
    (16,"PT. Sukawarna Bhumi Kencana","Vila Istana Bunga","2024","Waste Management"),
    (17,"PT. Hexa Pilar Utama","Baltos Mall","2022 - 2024","Waste Management"),
]

def make_row(no, client, loc, year, scope):
    badge_color = "baraya" if scope == "Waste Management" else "blue"
    return f'<tr class="hover:bg-baraya-50/50 transition-colors"><td class="px-6 py-3 text-sm font-medium text-slate-900">{no}</td><td class="px-6 py-3 text-sm text-slate-700">{client}</td><td class="px-6 py-3 text-sm text-slate-500">{loc}</td><td class="px-6 py-3 text-sm text-slate-500">{year}</td><td class="px-6 py-3"><span class="inline-flex px-2.5 py-0.5 bg-{badge_color}-50 text-{badge_color}-700 text-xs font-semibold rounded-full">{scope}</span></td></tr>'

VISIBLE_ROWS = "\n".join(make_row(*r) for r in CLIENT_ROWS_DATA)
HIDDEN_ROWS = "\n".join(make_row(*r) for r in HIDDEN_ROWS_DATA)

MOBILE_CARDS = [
    ("PT. Bintang Bangun Mandiri","Paris Van Java Mall","2018 - Present"),
    ("PT. Citra Buana Prasida, Tbk.","Paskal Hyper Square","2023 - Present"),
    ("PT. Tritunggal Lestari","Pullman Bandung Grand Central","2025 - Present"),
    ("PT. Patra Jasa","Patra Bandung Hotel","2023 - Present"),
    ("PT. Bandung Tatanan Kota","Kawasan Summarecon Bandung","2025 - Present"),
]
MOBILE_HTML = "\n".join(f'<div class="bg-white rounded-lg p-4 border border-slate-200"><p class="font-heading font-semibold text-sm text-slate-900">{c}</p><p class="text-xs text-slate-500 mt-1">{l} &middot; {y}</p><span class="inline-flex mt-2 px-2.5 py-0.5 bg-baraya-50 text-baraya-700 text-xs font-semibold rounded-full">Waste Management</span></div>' for c, l, y in MOBILE_CARDS)

CLIENTS = f"""
  <!-- ===== [6] CLIENTS ===== -->
  <section id="clients" class="bg-slate-50 py-20 md:py-28">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4">Klien &amp; Proyek</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">Dipercaya oleh Berbagai Industri</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-600 leading-relaxed">Dari pusat perbelanjaan hingga hotel bintang lima, kami melayani klien-klien terkemuka di Bandung Raya.</p>
      </div>
      <div data-aos="fade-up" data-aos-delay="100" class="overflow-hidden mb-12 md:mb-16">
        <div class="flex animate-marquee">{MARQUEE_HTML}</div>
      </div>
      <div data-aos="fade-up" data-aos-delay="200" x-data="{{ showAll: false }}">
        <div class="hidden md:block bg-white rounded-lg border border-slate-200 overflow-hidden">
          <table class="w-full">
            <thead><tr class="bg-baraya-900 text-white"><th class="px-6 py-4 text-left font-heading font-semibold text-sm">No</th><th class="px-6 py-4 text-left font-heading font-semibold text-sm">Klien</th><th class="px-6 py-4 text-left font-heading font-semibold text-sm">Lokasi</th><th class="px-6 py-4 text-left font-heading font-semibold text-sm">Tahun</th><th class="px-6 py-4 text-left font-heading font-semibold text-sm">Lingkup</th></tr></thead>
            <tbody class="divide-y divide-slate-100">{VISIBLE_ROWS}</tbody>
            <tbody x-show="showAll" x-cloak x-transition class="divide-y divide-slate-100">{HIDDEN_ROWS}</tbody>
          </table>
        </div>
        <div class="md:hidden space-y-3">{MOBILE_HTML}</div>
        <div class="text-center mt-6">
          <button @click="showAll = !showAll" class="inline-flex items-center gap-2 px-6 py-3 bg-transparent hover:bg-baraya-50 text-baraya-900 font-heading font-semibold text-sm border-2 border-baraya-900 rounded-lg transition-all duration-300 cursor-pointer">
            <span x-text="showAll ? 'Sembunyikan' : 'Lihat Semua 17 Proyek'"></span>
            <svg class="w-4 h-4 transition-transform duration-300" :class="showAll && 'rotate-180'" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="m6 9 6 6 6-6"/></svg>
          </button>
        </div>
      </div>
    </div>
  </section>
"""

# ─── CERTIFICATIONS ─────────────────────────────────────────────────────────
CERT_DATA = [
    (0, "shield", "Nomor Induk Berusaha (NIB)", "No. 1008220067464", "21 Maret 2025"),
    (80, "file", "Perizinan Berbasis Risiko (RBA)", "Kep.Gub Jabar untuk PKPLH", "10 Agustus 2022"),
    (160, "file", "Sertifikat Standar 38110", "Pengumpulan Limbah Non-B3", "2 sertifikat aktif"),
    (0, "file", "Sertifikat Standar 38211", "Treatment &amp; Pembuangan Limbah Non-B3", "3 sertifikat aktif"),
    (80, "file", "Sertifikat Standar 71102", "Konsultasi Teknis &amp; Keinsinyuran", "27 Februari 2025"),
    (160, "receipt", "NPWP", "60.585.582.4-421.000", "Terdaftar"),
]
ICON_SHIELD = '<path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/>'
ICON_FILE = '<path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6"/><path d="m9 15 2 2 4-4"/>'
ICON_RECEIPT = '<path d="M4 2v20l2-1 2 1 2-1 2 1 2-1 2 1 2-1 2 1V2l-2 1-2-1-2 1-2-1-2 1-2-1-2 1Z"/><path d="M14 8H8"/><path d="M16 12H8"/><path d="M13 16H8"/>'
ICON_MAP = {"shield": ICON_SHIELD, "file": ICON_FILE, "receipt": ICON_RECEIPT}

def make_cert(delay, icon_key, title, detail, date):
    icon = ICON_MAP[icon_key]
    return f'<div data-aos="zoom-in" data-aos-delay="{delay}" class="bg-white rounded-lg p-6 border border-slate-200 border-l-4 border-l-baraya-500"><div class="flex items-start gap-4"><div class="w-10 h-10 rounded-lg bg-baraya-50 flex items-center justify-center flex-shrink-0"><svg class="w-5 h-5 text-baraya-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24" aria-hidden="true">{icon}</svg></div><div><h4 class="font-heading font-semibold text-base text-slate-900">{title}</h4><p class="font-body text-sm text-slate-500 mt-1">{detail}</p><p class="font-body text-xs text-slate-400 mt-0.5">{date}</p></div></div></div>'

CERTIFICATIONS = """
  <!-- ===== [7] CERTIFICATIONS ===== -->
  <section id="certifications" class="bg-white py-20 md:py-28">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4">Legalitas &amp; Kepatuhan</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">Tersertifikasi dan Sesuai Regulasi</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-600 leading-relaxed">Seluruh operasional kami didukung oleh perizinan resmi dan sertifikasi standar yang berlaku.</p>
      </div>
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
""" + "\n".join(make_cert(*c) for c in CERT_DATA) + """
      </div>
    </div>
  </section>
"""

# ─── PARTNERS ───────────────────────────────────────────────────────────────
PARTNERS = """
  <!-- ===== [8] PARTNERS ===== -->
  <section id="partners" class="bg-slate-50 py-20 md:py-28">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4">Kerjasama Operasional</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">Mitra Kerja Kami (KSO)</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-600 leading-relaxed">Kolaborasi strategis dengan mitra terpercaya untuk memberikan layanan terbaik.</p>
      </div>
      <div class="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-5 gap-6">
        <div data-aos="fade-up" data-aos-delay="0" class="bg-white rounded-lg p-6 border border-slate-200 hover:border-baraya-200 transition-colors duration-300 text-center">
          <img src="pt buana consulting group.png" alt="PT. Buana Consulting Group" class="h-12 mx-auto mb-4 object-contain" width="120" height="48">
          <h4 class="font-heading font-semibold text-sm text-slate-900">PT. Buana Consulting Group</h4>
          <p class="font-body text-xs text-slate-500 mt-1">Management Counsel</p>
        </div>
        <div data-aos="fade-up" data-aos-delay="80" class="bg-white rounded-lg p-6 border border-slate-200 hover:border-baraya-200 transition-colors duration-300 text-center">
          <img src="pt bima perkasa persada.png" alt="PT. Bima Perkasa Persada" class="h-12 mx-auto mb-4 object-contain" width="120" height="48">
          <h4 class="font-heading font-semibold text-sm text-slate-900">PT. Bima Perkasa Persada</h4>
          <p class="font-body text-xs text-slate-500 mt-1">General Trading</p>
        </div>
        <div data-aos="fade-up" data-aos-delay="160" class="bg-white rounded-lg p-6 border border-slate-200 hover:border-baraya-200 transition-colors duration-300 text-center">
          <img src="pt putra naya perkasa.png" alt="PT. Putra Naya Perkasa" class="h-12 mx-auto mb-4 object-contain" width="120" height="48">
          <h4 class="font-heading font-semibold text-sm text-slate-900">PT. Putra Naya Perkasa</h4>
          <p class="font-body text-xs text-slate-500 mt-1">Transporter B3</p>
        </div>
        <div data-aos="fade-up" data-aos-delay="240" class="bg-white rounded-lg p-6 border border-slate-200 hover:border-baraya-200 transition-colors duration-300 text-center">
          <div class="w-12 h-12 rounded-full bg-baraya-50 flex items-center justify-center mx-auto mb-4"><span class="font-heading font-bold text-lg text-baraya-500">GT</span></div>
          <h4 class="font-heading font-semibold text-sm text-slate-900">PT. Ganesha Technology</h4>
          <p class="font-body text-xs text-slate-500 mt-1">WWT &amp; Chemical Supplier</p>
        </div>
        <div data-aos="fade-up" data-aos-delay="320" class="bg-white rounded-lg p-6 border border-slate-200 hover:border-baraya-200 transition-colors duration-300 text-center col-span-2 md:col-span-1">
          <img src="pt gada paku bhumi.png" alt="PT. Gada Paku Bhumi" class="h-12 mx-auto mb-4 object-contain" width="120" height="48">
          <h4 class="font-heading font-semibold text-sm text-slate-900">PT. Gada Paku Bhumi</h4>
          <p class="font-body text-xs text-slate-500 mt-1">Service System &amp; Management</p>
        </div>
      </div>
    </div>
  </section>
"""

# ─── GALLERY ────────────────────────────────────────────────────────────────
GALLERY = """
  <!-- ===== [9] GALLERY ===== -->
  <section id="gallery" class="bg-white py-20 md:py-28">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-500 bg-baraya-50 px-3 py-1 rounded-full mb-4">Galeri</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-slate-900 tracking-tight mb-4">Pengalaman Proyek Kami</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-600 leading-relaxed">Dokumentasi kegiatan operasional dan kolaborasi kami dengan berbagai instansi.</p>
      </div>
      <div class="grid grid-cols-2 md:grid-cols-4 gap-4">
        <div data-aos="fade-up" class="col-span-2 row-span-2 relative group rounded-lg overflow-hidden border border-slate-200" style="background:linear-gradient(135deg,#006738 0%,#004d2a 100%);min-height:320px">
          <div class="absolute inset-0 flex flex-col items-center justify-center p-8 text-center">
            <svg class="w-16 h-16 text-white/30 mb-4" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4 4v5h.582m15.356 2A8.001 8.001 0 0 0 4.582 9m0 0H9m11 11v-5h-.581m0 0a8.003 8.003 0 0 1-15.357-2m15.357 2H15"/></svg>
            <h4 class="font-heading font-semibold text-lg text-white mb-2">Pengelolaan Limbah Organik &amp; Non-Organik</h4>
            <p class="font-body text-sm text-slate-300">Pemrosesan, pembuangan, dan penjualan limbah non-B3 secara bertanggung jawab</p>
          </div>
          <div class="absolute inset-0 bg-baraya-500/0 group-hover:bg-baraya-500/10 transition-colors duration-300"></div>
        </div>
        <div data-aos="fade-up" data-aos-delay="100" class="relative group rounded-lg overflow-hidden border border-slate-200" style="background:linear-gradient(135deg,#0f172a 0%,#006738 100%);min-height:150px">
          <div class="absolute inset-0 flex flex-col items-center justify-center p-4 text-center">
            <svg class="w-10 h-10 text-white/30 mb-2" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M18 18.72a9.094 9.094 0 0 0 3.741-.479 3 3 0 0 0-4.682-2.72m.94 3.198.001.031c0 .225-.012.447-.037.666A11.944 11.944 0 0 1 12 21c-2.17 0-4.207-.576-5.963-1.584A6.062 6.062 0 0 1 6 18.719m12 0a5.971 5.971 0 0 0-.941-3.197m0 0A5.995 5.995 0 0 0 12 12.75a5.995 5.995 0 0 0-5.058 2.772m0 0a3 3 0 0 0-4.681 2.72 8.986 8.986 0 0 0 3.74.477m.94-3.197a5.971 5.971 0 0 0-.94 3.197M15 6.75a3 3 0 1 1-6 0 3 3 0 0 1 6 0Zm6 3a2.25 2.25 0 1 1-4.5 0 2.25 2.25 0 0 1 4.5 0Zm-13.5 0a2.25 2.25 0 1 1-4.5 0 2.25 2.25 0 0 1 4.5 0Z"/></svg>
            <h4 class="font-heading font-semibold text-sm text-white">Meeting DLHK</h4>
            <p class="font-body text-xs text-slate-300 mt-1">Kota Bandung &amp; Jabar</p>
          </div>
        </div>
        <div data-aos="fade-up" data-aos-delay="200" class="relative group rounded-lg overflow-hidden border border-slate-200" style="background:linear-gradient(135deg,#004d2a 0%,#003d21 100%);min-height:150px">
          <div class="absolute inset-0 flex flex-col items-center justify-center p-4 text-center">
            <svg class="w-10 h-10 text-white/30 mb-2" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15 10.5a3 3 0 1 1-6 0 3 3 0 0 1 6 0Z"/><path stroke-linecap="round" stroke-linejoin="round" d="M19.5 10.5c0 7.142-7.5 11.25-7.5 11.25S4.5 17.642 4.5 10.5a7.5 7.5 0 1 1 15 0Z"/></svg>
            <h4 class="font-heading font-semibold text-sm text-white">Site Visit Satgas</h4>
            <p class="font-body text-xs text-slate-300 mt-1">Citarum Harum</p>
          </div>
        </div>
        <div data-aos="fade-up" data-aos-delay="100" class="relative group rounded-lg overflow-hidden border border-slate-200" style="background:linear-gradient(135deg,#2b5619 0%,#006738 100%);min-height:150px">
          <div class="absolute inset-0 flex flex-col items-center justify-center p-4 text-center">
            <svg class="w-10 h-10 text-white/30 mb-2" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path d="M14 18V6a2 2 0 0 0-2-2H4a2 2 0 0 0-2 2v11a1 1 0 0 0 1 1h2"/><path d="M15 18H9"/><path d="M19 18h2a1 1 0 0 0 1-1v-3.65a1 1 0 0 0-.22-.624l-3.48-4.35A1 1 0 0 0 17.52 8H14"/><circle cx="17" cy="18" r="2"/><circle cx="7" cy="18" r="2"/></svg>
            <h4 class="font-heading font-semibold text-sm text-white">Operasional Harian</h4>
            <p class="font-body text-xs text-slate-300 mt-1">Pengangkutan &amp; Logistik</p>
          </div>
        </div>
        <div data-aos="fade-up" data-aos-delay="200" class="relative group rounded-lg overflow-hidden border border-slate-200" style="background:linear-gradient(135deg,#326c1a 0%,#58af2c 100%);min-height:150px">
          <div class="absolute inset-0 flex flex-col items-center justify-center p-4 text-center">
            <svg class="w-10 h-10 text-white/30 mb-2" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path d="M11 20A7 7 0 0 1 9.8 6.9C15.5 4.9 17 3.5 17 3.5s1.5 2.5 2.8 6.4A7 7 0 0 1 11 20z"/><path d="M2 21c0-3 1.85-5.36 5.08-6C9.5 14.52 12 13 13 12"/></svg>
            <h4 class="font-heading font-semibold text-sm text-white">BSF Farming</h4>
            <p class="font-body text-xs text-slate-300 mt-1">Sirkularitas Biologis</p>
          </div>
        </div>
      </div>
    </div>
  </section>
"""

# ─── CONTACT + FOOTER ───────────────────────────────────────────────────────
CONTACT = """
  <!-- ===== [10] CONTACT ===== -->
  <section id="contact" class="py-20 md:py-28" style="background:linear-gradient(180deg,#006738 0%,#004d2a 100%)">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
      <div class="text-center max-w-3xl mx-auto mb-12 md:mb-16">
        <span data-aos="fade-up" class="inline-block font-body text-xs font-semibold uppercase tracking-wider text-baraya-300 bg-white/10 border border-white/15 px-3 py-1 rounded-full mb-4">Hubungi Kami</span>
        <h2 data-aos="fade-up" data-aos-delay="100" class="font-heading text-3xl md:text-4xl font-bold text-white tracking-tight mb-4">Siap Menjadi Mitra Pengelolaan Limbah Anda</h2>
        <p data-aos="fade-up" data-aos-delay="200" class="font-body text-base md:text-lg text-slate-300 leading-relaxed">Hubungi kami untuk konsultasi dan penawaran kerjasama pengelolaan limbah.</p>
      </div>
      <div class="grid grid-cols-1 lg:grid-cols-12 gap-8 lg:gap-12">
        <div class="lg:col-span-5 space-y-6" data-aos="fade-right" data-aos-duration="700">
          <div class="bg-white/10 border border-white/15 rounded-lg p-6">
            <div class="flex items-start gap-4">
              <div class="w-10 h-10 rounded-lg bg-baraya-500/20 flex items-center justify-center flex-shrink-0"><svg class="w-5 h-5 text-baraya-300" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg></div>
              <div><h4 class="font-heading font-semibold text-base text-white">Head Office</h4><p class="font-body text-sm text-slate-300 mt-1">Ruko Town Place, Jl. Sentra Raya No. 05, Kel. Baros, Kec. Cimahi Tengah, Kota Cimahi, Jawa Barat 40521</p></div>
            </div>
          </div>
          <div class="bg-white/10 border border-white/15 rounded-lg p-6">
            <div class="flex items-start gap-4">
              <div class="w-10 h-10 rounded-lg bg-baraya-500/20 flex items-center justify-center flex-shrink-0"><svg class="w-5 h-5 text-baraya-300" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M20 10c0 6-8 12-8 12s-8-6-8-12a8 8 0 0 1 16 0Z"/><circle cx="12" cy="10" r="3"/></svg></div>
              <div><h4 class="font-heading font-semibold text-base text-white">Workshop / Warehouse</h4><p class="font-body text-sm text-slate-300 mt-1">Jl. Peuris No. 22, Kel. Margaasih, Kec. Margaasih, Kabupaten Bandung, Jawa Barat 40214</p></div>
            </div>
          </div>
          <div class="bg-white/10 border border-white/15 rounded-lg p-6 space-y-4">
            <div class="flex items-center gap-4">
              <div class="w-10 h-10 rounded-lg bg-baraya-500/20 flex items-center justify-center flex-shrink-0"><svg class="w-5 h-5 text-baraya-300" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"/></svg></div>
              <div><p class="font-body text-xs text-slate-400 uppercase tracking-wider">Email</p><a href="mailto:pt.barayalimasodara@gmail.com" class="font-body text-sm text-white hover:text-baraya-300 transition-colors">pt.barayalimasodara@gmail.com</a></div>
            </div>
            <div class="flex items-center gap-4">
              <div class="w-10 h-10 rounded-lg bg-baraya-500/20 flex items-center justify-center flex-shrink-0"><svg class="w-5 h-5 text-baraya-300" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72 12.84 12.84 0 0 0 .7 2.81 2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45 12.84 12.84 0 0 0 2.81.7A2 2 0 0 1 22 16.92z"/></svg></div>
              <div><p class="font-body text-xs text-slate-400 uppercase tracking-wider">Telepon</p><a href="tel:02252392091" class="font-body text-sm text-white hover:text-baraya-300 transition-colors">022 5239 2091</a></div>
            </div>
          </div>
        </div>
        <div class="lg:col-span-7" data-aos="fade-left" data-aos-duration="700" data-aos-delay="200">
          <div class="bg-white/10 border border-white/15 rounded-lg p-6 md:p-8" x-data="{ submitted: false }">
            <form x-show="!submitted" @submit.prevent="submitted = true" class="space-y-5">
              <div><label for="company" class="block font-body text-sm font-medium text-slate-200 mb-1.5">Nama Perusahaan <span class="text-baraya-400">*</span></label><input type="text" id="company" name="company" required autocomplete="organization" class="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-slate-400 font-body text-sm focus:outline-none focus:border-baraya-400 focus:ring-2 focus:ring-baraya-400/30 transition-colors" placeholder="PT. Nama Perusahaan Anda"></div>
              <div class="grid grid-cols-1 sm:grid-cols-2 gap-5">
                <div><label for="email" class="block font-body text-sm font-medium text-slate-200 mb-1.5">Email <span class="text-baraya-400">*</span></label><input type="email" id="email" name="email" required autocomplete="email" class="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-slate-400 font-body text-sm focus:outline-none focus:border-baraya-400 focus:ring-2 focus:ring-baraya-400/30 transition-colors" placeholder="email@perusahaan.com"></div>
                <div><label for="phone" class="block font-body text-sm font-medium text-slate-200 mb-1.5">No. Telepon</label><input type="tel" id="phone" name="phone" autocomplete="tel" class="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-slate-400 font-body text-sm focus:outline-none focus:border-baraya-400 focus:ring-2 focus:ring-baraya-400/30 transition-colors" placeholder="08xx xxxx xxxx"></div>
              </div>
              <div><label for="message" class="block font-body text-sm font-medium text-slate-200 mb-1.5">Pesan <span class="text-baraya-400">*</span></label><textarea id="message" name="message" rows="4" required class="w-full px-4 py-3 bg-white/10 border border-white/20 rounded-lg text-white placeholder-slate-400 font-body text-sm focus:outline-none focus:border-baraya-400 focus:ring-2 focus:ring-baraya-400/30 transition-colors resize-none" placeholder="Ceritakan kebutuhan pengelolaan limbah Anda..."></textarea></div>
              <button type="submit" class="inline-flex items-center gap-2 px-8 py-4 bg-baraya-500 hover:bg-baraya-600 text-white font-heading font-semibold text-base rounded-lg hover:shadow-sm transform hover:-translate-y-0.5 transition-all duration-300 cursor-pointer w-full sm:w-auto justify-center">
                Kirim Pesan <svg class="w-5 h-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path d="m22 2-7 20-4-9-9-4Z"/><path d="m22 2-11 11"/></svg>
              </button>
            </form>
            <div x-show="submitted" x-cloak class="text-center py-12">
              <div class="w-16 h-16 rounded-full bg-baraya-500/20 flex items-center justify-center mx-auto mb-4"><svg class="w-8 h-8 text-baraya-400" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="m9 12 2 2 4-4"/><circle cx="12" cy="12" r="10"/></svg></div>
              <h4 class="font-heading font-semibold text-xl text-white mb-2">Pesan Terkirim!</h4>
              <p class="font-body text-sm text-slate-300">Terima kasih atas minat Anda. Tim kami akan segera menghubungi Anda.</p>
              <button @click="submitted = false" class="mt-6 inline-flex items-center gap-2 px-6 py-3 bg-white/10 border border-white/20 text-white font-heading font-semibold text-sm rounded-lg hover:bg-white/20 transition-colors cursor-pointer">Kirim Pesan Lagi</button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </section>
  </main>
"""

FOOTER = """
  <!-- ===== FOOTER ===== -->
  <footer class="bg-[#003d21] border-t border-white/10">
    <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-10">
      <div class="grid grid-cols-1 md:grid-cols-3 gap-8 items-center">
        <div>
          <img src="LOGO - PT. BARAYA LIMA SODARA (BARU).png" alt="PT. Baraya Lima Sodara" class="h-10 w-auto mb-3" width="40" height="40">
          <p class="font-body text-sm text-slate-400">Waste Management &amp; Utilization</p>
        </div>
        <nav class="flex flex-wrap gap-x-6 gap-y-2 md:justify-center" aria-label="Footer navigation">
          <a href="#hero" class="font-body text-sm text-slate-400 hover:text-white transition-colors">Beranda</a>
          <a href="#about" class="font-body text-sm text-slate-400 hover:text-white transition-colors">Tentang</a>
          <a href="#services" class="font-body text-sm text-slate-400 hover:text-white transition-colors">Layanan</a>
          <a href="#clients" class="font-body text-sm text-slate-400 hover:text-white transition-colors">Klien</a>
          <a href="#contact" class="font-body text-sm text-slate-400 hover:text-white transition-colors">Kontak</a>
        </nav>
        <p class="font-body text-sm text-slate-500 md:text-right">&copy; 2026 PT. Baraya Lima Sodara.<br>All rights reserved.</p>
      </div>
    </div>
  </footer>

  <!-- AOS JS -->
  <script src="https://cdn.jsdelivr.net/npm/aos@2.3.4/dist/aos.js"></script>
  <script>AOS.init({ duration: 600, easing: 'ease-out', once: true, offset: 80 });</script>
</body>
</html>
"""

# ─── ASSEMBLE ───────────────────────────────────────────────────────────────
with open(OUTPUT, "w", encoding="utf-8") as f:
    f.write(HEAD)
    f.write(NAVBAR)
    f.write(HERO)
    f.write(ABOUT)
    f.write(SERVICES)
    f.write(WHY_US)
    f.write(CLIENTS)
    f.write(CERTIFICATIONS)
    f.write(PARTNERS)
    f.write(GALLERY)
    f.write(CONTACT)
    f.write(FOOTER)

size = os.path.getsize(OUTPUT)
print(f"SUCCESS: index.html written ({size:,} bytes)")
