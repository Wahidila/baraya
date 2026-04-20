import re

with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Remove certifications section
content = re.sub(r'[ \t]*<!-- ===== \[7\] CERTIFICATIONS ===== -->\n.*?</section>\n', '', content, flags=re.DOTALL)

# 2. Remove desktop nav link
content = re.sub(r'[ \t]*<a href="#certifications"\n[ \t]*class="[^"]*">Sertifikasi</a>\n', '', content)

# 3. Remove mobile nav link
content = re.sub(r'[ \t]*<a href="#certifications" @click="mobileOpen=false"\n[ \t]*class="[^"]*">Sertifikasi</a>\n', '', content)

# 4. Modify hero stat target number
content = content.replace('data-target="15"', 'data-target="5"')

# 5. Modify hero stat text
content = content.replace('Sertifikasi &amp; Izin', 'Mitra Strategis')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print('Done!')
