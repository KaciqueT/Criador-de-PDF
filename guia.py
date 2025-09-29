from fpdf import FPDF
import os
import re

def split_long_word(word: str, pdf: FPDF, max_width: float):
    """Divide uma palavra muito longa em pedaços menores que cabem em max_width."""
    parts = []
    curr = ""
    for ch in word:
        if pdf.get_string_width(curr + ch) <= max_width:
            curr += ch
        else:
            if curr:
                parts.append(curr)
            curr = ch
    if curr:
        parts.append(curr)
    return parts

# ---- CONFIGURAÇÃO DO PDF ----
pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.set_left_margin(15)
pdf.set_right_margin(15)
pdf.add_page()

deja_path_regular = r"C:\Users\KaiquePC\AppData\Local\Microsoft\Windows\Fonts\DejaVuSans.ttf"
deja_path_bold = r"C:\Users\KaiquePC\AppData\Local\Microsoft\Windows\Fonts\DejaVuSans-Bold.ttf"

pdf.add_font("DejaVu", "", fname=deja_path_regular, uni=True)
pdf.add_font("DejaVu", "B", fname=deja_path_bold, uni=True)

# título
pdf.set_font("DejaVu", "B", size=16)
pdf.cell(
    0, 10,
    "Guia de Prospecção para Editores de Vídeo (Freelas Remotos)",
    new_x="LMARGIN", new_y="NEXT", align='C'
)
pdf.ln(9)

# conteúdo
content = """
🎯 PERFIL DO CLIENTE IDEAL

Clientes que costumam precisar de edição de vídeo remota:

- Influenciadores e creators (YouTube, Instagram, TikTok)

- Infoprodutores (Hotmart, Kiwify, etc.)

- Pequenas empresas e marcas

- Agências de marketing

- Podcasts e canais de cortes

- Cursos online e mentores


📬 ROTEIRO DE ABORDAGEM INICIAL

Assunto (email): Editor de vídeo disponível para projetos remotos

Mensagem:

Olá, [nome]! Tudo bem?

Vi que você produz [tipo de conteúdo] e imaginei que poderia estar procurando alguém para te ajudar com a edição de vídeos.

Sou editor de vídeo com experiência em [tipo de trabalho]. Entrego o material com qualidade, rapidez e pronto para publicação.

Aqui está um portfólio com alguns dos meus trabalhos: [link do portfólio]

Se quiser, posso te enviar uma amostra gratuita com base em um vídeo seu.

Me avisa se tiver interesse :)

Grande abraço!

[Seu nome]

[Seu contato]

✅ DICAS PRÁTICAS POR CANAL

Instagram:

- Envie DMs e comente nos posts para chamar atenção

LinkedIn:

- Conecte com donos de negócios, criadores e marketers

Email:

- Use assunto claro, envie portfólio de cara

WhatsApp:

- Só use se já tiver abertura com a pessoa

🧰 FERRAMENTAS ÚTEIS

- Canva, CapCut Pro, Adobe Premiere, DaVinci

- Google Drive ou YouTube (não listado) para mostrar vídeos

- Linktree para agrupar seus links

- Notion ou Trello para organizar leads


📈 EXEMPLO DE ESTRUTURA DE PORTFÓLIO

/Portfólio Edição de Vídeo/

  ├── Reels e Shorts/

  ├── Vídeos para YouTube/

  ├── Antes e Depois/

  └── Feedbacks de clientes/

DICA FINAL: Seja direto, educado, profissional e ofereça algo de valor logo no primeiro contato (ex: amostra gratuita).

Boa sorte!
"""

# largura útil
effective_width = pdf.w - pdf.l_margin - pdf.r_margin
line_height = 7

# regex simples para detectar emojis comuns
emoji_pattern = re.compile(r"[🎯📬✅🧰📈]")

for line in content.split('\n'):
    if line.strip() == "":
        pdf.ln(5)
        continue

    # escolher fonte: bold se linha contém emoji
    if emoji_pattern.search(line):
        pdf.set_font("DejaVu", "B", size=13)
    else:
        pdf.set_font("DejaVu", "", size=12)

    # quebra palavras grandes
    words = line.split(' ')
    safe_words = []
    for w in words:
        if pdf.get_string_width(w) <= effective_width:
            safe_words.append(w)
        else:
            parts = split_long_word(w, pdf, max_width=effective_width)
            safe_words.extend(parts)

    safe_line = " ".join(safe_words)
    pdf.multi_cell(effective_width, line_height, safe_line, align='J')

# salva
out_name = "Guia_Prospecao_Edicao_Video_Remoto.pdf"
pdf.output(out_name)
print(f"PDF gerado com sucesso: {os.path.abspath(out_name)}")