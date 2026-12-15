"""Regenerate static visuals on purpose, never in the stats workflow."""
import base64
from design import THEMES, ROOT, atomic_svg, box, frame, label

PROJECTS = (
    ("gateway", "01 / BACKEND RELIABILITY", "Reliable Webhook Gateway", ("Webhook event", "Durable store", "Retry worker", "Mock CRM")),
    ("copilot", "02 / APPLIED AI", "Support Engineer Copilot", ("Question", "Retrieval", "Evidence check", "Cite or hand off")),
    ("whatsapp", "03 / BUSINESS AUTOMATION", "WhatsApp AI Assistant", ("WhatsApp", "n8n workflow", "Google Docs", "Reply + log")),
    ("release", "04 / DELIVERY SAFETY", "Secure Release Pipeline", ("Candidate", "Health gate", "Block on failure", "Keep stable")),
)

def chart(theme, title, kicker, nodes, color):
    _,edge,ink,sub,panel,_ = theme
    content = label(31,37,kicker,color,17,700)+label(29,81,title,ink,35,720)
    for i,step in enumerate(nodes):
        x=30+i*177
        content += box(x,112,169,51,panel,9)
        content += label(x+84.5,144,step,ink,19,650,"middle")
        if i<3:
            content += f'<path d="M{x+169} 137h8" stroke="{color}" stroke-width="2"/>'
    return frame(187,theme,content,f"{title}: " + " → ".join(nodes))

def banner(theme, jpeg, dark):
    bg,edge,ink,sub,panel,acc = theme
    gradient = "#203553" if dark else "#E4EFF8"
    defs = (f'<linearGradient id="surface" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{gradient}"/>'
            f'<stop offset="1" stop-color="{bg}"/></linearGradient>'
            '<clipPath id="portrait"><rect x="555" y="37" width="165" height="210" rx="16"/></clipPath>')
    body = box(1,1,758,282,"url(#surface)",20)
    body += f'<path d="M491 50h38v37h26M472 220h54v-37h29M723 82h19M723 201h19" fill="none" stroke="{edge}" stroke-width="1.5"/>'
    body += f'<rect x="550" y="32" width="175" height="220" rx="21" fill="{panel}" stroke="{acc[0]}"/>'
    body += (f'<image x="555" y="37" width="165" height="210" preserveAspectRatio="xMidYMid slice" '
             f'clip-path="url(#portrait)" xlink:href="data:image/jpeg;base64,{jpeg}"/>')
    body += box(33,35,9,9,acc[0],2)+label(52,46,"RITHESH N / ENGINEERING",acc[0],17,750)
    body += label(31,115,"From first answer",ink,51,750)
    body += label(31,174,"to reliable delivery.",ink,51,750)
    body += label(33,226,"Applied AI · Backend · DevOps",sub,24,650)
    return frame(284,theme,body,"From first answer to reliable delivery. Original portrait of Rithesh N.",defs)

def main():
    jpeg=base64.b64encode((ROOT/"profile/avatar.jpg").read_bytes()).decode("ascii")
    for name,theme in THEMES.items():
        art={"header":banner(theme,jpeg,name=="dark"),
             "approach":chart(theme,"How I approach a build","ENGINEERING MINDSET",
                              ("User problem","Connect systems","Check evidence","Design recovery"),theme[-1][0])}
        art.update({f"project-{slug}":chart(theme,title,kicker,nodes,theme[-1][i])
                    for i,(slug,kicker,title,nodes) in enumerate(PROJECTS)})
        for key,svg in art.items():
            atomic_svg(ROOT/f"cards/{key}-{name}.svg",svg)
    print("Updated static assets for both themes.")

if __name__=="__main__":
    main()
