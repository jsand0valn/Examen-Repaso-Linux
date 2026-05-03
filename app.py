import streamlit as st

# Configuración de página
st.set_page_config(page_title="Master Linux Exam 80Q", page_icon="🐧", layout="wide")

# BANCO DE 80 PREGUNTAS
banco_preguntas = [
    # 1. Navegación y Terminal (6)
    {"tema": "Navegación", "q": "¿Qué comando muestra la ruta del directorio actual?", "ops": ["ls", "pwd", "cd", "dir"], "cor": "pwd"},
    {"tema": "Navegación", "q": "¿Cómo se regresa al directorio 'Home' del usuario?", "ops": ["cd /", "cd ..", "cd ~", "cd -"], "cor": "cd ~"},
    {"tema": "Navegación", "q": "¿Qué hace el comando 'history'?", "ops": ["Muestra archivos", "Muestra comandos previos", "Borra el disco", "Muestra la hora"], "cor": "Muestra comandos previos"},
    {"tema": "Navegación", "q": "¿Cuál es el símbolo del directorio raíz?", "ops": ["~", "/", ".", ".."], "cor": "/"},
    {"tema": "Navegación", "q": "¿Cómo autocompletas un comando en la terminal?", "ops": ["Ctrl+C", "Esc", "Tab", "Alt"], "cor": "Tab"},
    {"tema": "Navegación", "q": "¿Qué hace el comando 'cd -'?", "ops": ["Va a la raíz", "Va al home", "Va al anterior visitado", "Sale"], "cor": "Va al anterior visitado"},

    # 2. Gestión de Sistema de Archivos (6)
    {"tema": "Sistema Archivos", "q": "¿En qué carpeta están los archivos de configuración?", "ops": ["/bin", "/etc", "/var", "/usr"], "cor": "/etc"},
    {"tema": "Sistema Archivos", "q": "¿Dónde están los binarios esenciales del usuario?", "ops": ["/bin", "/etc", "/lib", "/dev"], "cor": "/bin"},
    {"tema": "Sistema Archivos", "q": "¿Qué directorio contiene archivos temporales?", "ops": ["/tmp", "/var", "/mnt", "/root"], "cor": "/tmp"},
    {"tema": "Sistema Archivos", "q": "¿Dónde se guardan los archivos de log?", "ops": ["/etc/log", "/var/log", "/bin/log", "/usr/log"], "cor": "/var/log"},
    {"tema": "Sistema Archivos", "q": "¿Qué carpeta contiene los archivos de arranque?", "ops": ["/boot", "/bin", "/sbin", "/root"], "cor": "/boot"},
    {"tema": "Sistema Archivos", "q": "¿Dónde se montan las memorias USB usualmente?", "ops": ["/mnt o /media", "/etc", "/bin", "/home"], "cor": "/mnt o /media"},

    # 3. Manejo de Archivos (6)
    {"tema": "Manejo Archivos", "q": "¿Qué comando borra un archivo?", "ops": ["remove", "del", "rm", "cp"], "cor": "rm"},
    {"tema": "Manejo Archivos", "q": "¿Cómo se copia un directorio y su contenido?", "ops": ["cp -d", "cp -r", "cp -f", "cp -x"], "cor": "cp -r"},
    {"tema": "Manejo Archivos", "q": "¿Qué comando renombra un archivo?", "ops": ["rn", "name", "mv", "move"], "cor": "mv"},
    {"tema": "Manejo Archivos", "q": "¿Qué hace 'touch'?", "ops": ["Borra", "Crea vacíos", "Mueve", "Edita"], "cor": "Crea vacíos"},
    {"tema": "Manejo Archivos", "q": "¿Qué comando muestra el final de un archivo?", "ops": ["head", "tail", "cat", "less"], "cor": "tail"},
    {"tema": "Manejo Archivos", "q": "¿Cómo se crean directorios anidados (padres)?", "ops": ["mkdir -p", "mkdir -r", "mkdir -v", "mkdir -f"], "cor": "mkdir -p"},

    # 4. Permisos (7)
    {"tema": "Permisos", "q": "¿Qué número representa el permiso de ejecución?", "ops": ["4", "2", "1", "0"], "cor": "1"},
    {"tema": "Permisos", "q": "¿Qué significa el permiso 777?", "ops": ["Lectura", "Acceso total", "Solo dueño", "Bloqueado"], "cor": "Acceso total"},
    {"tema": "Permisos", "q": "¿Qué comando cambia el dueño de un archivo?", "ops": ["chmod", "chown", "chgrp", "useradd"], "cor": "chown"},
    {"tema": "Permisos", "q": "¿Qué permiso es 'r-x' en número?", "ops": ["7", "6", "5", "4"], "cor": "5"},
    {"tema": "Permisos", "q": "¿Cómo se quita el permiso de escritura al grupo?", "ops": ["chmod g-w", "chmod u-w", "chmod o-w", "chmod a-w"], "cor": "chmod g-w"},
    {"tema": "Permisos", "q": "¿Qué comando cambia los permisos?", "ops": ["chperm", "chown", "chmod", "rights"], "cor": "chmod"},
    {"tema": "Permisos", "q": "Si un archivo tiene 644, ¿quién puede escribir?", "ops": ["Nadie", "Solo el dueño", "El grupo", "Todos"], "cor": "Solo el dueño"},

    # 5. Redirección y Tuberías (6)
    {"tema": "Redirección", "q": "¿Qué símbolo sobrescribe un archivo con la salida?", "ops": [">", ">>", "|", "2>"], "cor": ">"},
    {"tema": "Redirección", "q": "¿Qué símbolo añade salida al final de un archivo?", "ops": [">", ">>", "|", "&"], "cor": ">>"},
    {"tema": "Redirección", "q": "¿Qué hace la tubería | ?", "ops": ["Borra", "Conecta salida con entrada", "Redirige errores", "Pausa"], "cor": "Conecta salida con entrada"},
    {"tema": "Redirección", "q": "¿Cómo rediriges el error (stderr)?", "ops": ["1>", "2>", "e>", "err>"], "cor": "2>"},
    {"tema": "Redirección", "q": "¿Qué hace 'cat a.txt > b.txt'?", "ops": ["Copia a en b", "Une a y b", "Borra a", "Muestra b"], "cor": "Copia a en b"},
    {"tema": "Redirección", "q": "¿Qué comando cuenta líneas de una salida?", "ops": ["count", "wc -l", "grep", "sort"], "cor": "wc -l"},

    # 6. Búsqueda (6)
    {"tema": "Búsqueda", "q": "¿Qué comando busca patrones de texto?", "ops": ["find", "grep", "look", "search"], "cor": "grep"},
    {"tema": "Búsqueda", "q": "¿Cómo buscas archivos por nombre en el disco?", "ops": ["find", "grep", "where", "cat"], "cor": "find"},
    {"tema": "Búsqueda", "q": "¿Qué bandera de grep ignora mayúsculas?", "ops": ["-v", "-n", "-i", "-l"], "cor": "-i"},
    {"tema": "Búsqueda", "q": "¿Qué bandera de grep invierte la búsqueda?", "ops": ["-i", "-v", "-x", "-n"], "cor": "-v"},
    {"tema": "Búsqueda", "q": "¿Qué hace 'locate'?", "ops": ["Busca indexado", "Busca real", "Borra", "IP"], "cor": "Busca indexado"},
    {"tema": "Búsqueda", "q": "¿Cómo buscas archivos mayores a 100MB con find?", "ops": ["-size +100M", "-big 100M", "-max 100M", "-weight 100M"], "cor": "-size +100M"},

    # 7. Gestión de Procesos (6)
    {"tema": "Procesos", "q": "¿Qué comando muestra los procesos en tiempo real?", "ops": ["ps", "top", "list", "kill"], "cor": "top"},
    {"tema": "Procesos", "q": "¿Qué comando termina un proceso por su PID?", "ops": ["stop", "kill", "end", "exit"], "cor": "kill"},
    {"tema": "Procesos", "q": "¿Qué señal envía kill -9?", "ops": ["SIGTERM", "SIGINT", "SIGKILL", "SIGSTOP"], "cor": "SIGKILL"},
    {"tema": "Procesos", "q": "¿Qué comando muestra tus procesos actuales?", "ops": ["ps", "ls", "who", "jobs"], "cor": "ps"},
    {"tema": "Procesos", "q": "¿Qué hace 'bg'?", "ops": ["Cierra", "Segundo plano", "Pausa", "Muestra"], "cor": "Segundo plano"},
    {"tema": "Procesos", "q": "¿Qué comando muestra el tiempo encendido?", "ops": ["time", "uptime", "last", "clock"], "cor": "uptime"},

    # 8. Compresión (6)
    {"tema": "Compresión", "q": "¿Qué comando maneja archivos .tar?", "ops": ["zip", "tar", "gzip", "compress"], "cor": "tar"},
    {"tema": "Compresión", "q": "¿Qué bandera de tar extrae archivos?", "ops": ["-c", "-x", "-v", "-z"], "cor": "-x"},
    {"tema": "Compresión", "q": "¿Qué bandera de tar comprime con gzip?", "ops": ["-j", "-z", "-g", "-c"], "cor": "-z"},
    {"tema": "Compresión", "q": "¿Qué comando comprime un archivo a .gz?", "ops": ["gzip", "zip", "tar", "gz"], "cor": "gzip"},
    {"tema": "Compresión", "q": "¿Qué bandera de tar crea un archivo nuevo?", "ops": ["-c", "-x", "-t", "-u"], "cor": "-c"},
    {"tema": "Compresión", "q": "¿Qué extensión usa bzip2?", "ops": [".gz", ".zip", ".bz2", ".tar"], "cor": ".bz2"},

    # 9. Usuarios y Grupos (6)
    {"tema": "Usuarios", "q": "¿Qué archivo contiene los nombres de usuario?", "ops": ["/etc/shadow", "/etc/passwd", "/etc/group", "/etc/users"], "cor": "/etc/passwd"},
    {"tema": "Usuarios", "q": "¿Qué comando crea un usuario?", "ops": ["useradd", "newuser", "add", "usermod"], "cor": "useradd"},
    {"tema": "Usuarios", "q": "¿Qué comando cambia la contraseña?", "ops": ["password", "passwd", "setpass", "change"], "cor": "passwd"},
    {"tema": "Usuarios", "q": "¿Qué comando borra un usuario?", "ops": ["userdel", "rmuser", "del", "remove"], "cor": "userdel"},
    {"tema": "Usuarios", "q": "¿Dónde están las contraseñas cifradas?", "ops": ["/etc/passwd", "/etc/shadow", "/etc/secret", "/var/shadow"], "cor": "/etc/shadow"},
    {"tema": "Usuarios", "q": "¿Qué comando crea un grupo?", "ops": ["groupadd", "newgroup", "addg", "groupmod"], "cor": "groupadd"},

    # 10. Administración (6)
    {"tema": "Administración", "q": "¿Qué comando da privilegios de root?", "ops": ["admin", "sudo", "su", "run"], "cor": "sudo"},
    {"tema": "Administración", "q": "¿Qué comando muestra el espacio en disco?", "ops": ["free", "df", "du", "ls"], "cor": "df"},
    {"tema": "Administración", "q": "¿Qué comando muestra el uso de RAM?", "ops": ["df", "mem", "free", "ram"], "cor": "free"},
    {"tema": "Administración", "q": "¿Qué comando apaga el sistema?", "ops": ["stop", "shutdown", "exit", "end"], "cor": "shutdown"},
    {"tema": "Administración", "q": "¿Qué comando muestra el kernel?", "ops": ["ver", "uname -r", "kernel", "os"], "cor": "uname -r"},
    {"tema": "Administración", "q": "¿Qué hace 'du -sh'?", "ops": ["Espacio total", "Espacio carpeta", "CPU", "Red"], "cor": "Espacio carpeta"},

    # 11. Gestión de Paquetes (6)
    {"tema": "Paquetes", "q": "¿Qué gestor usa Ubuntu/Debian?", "ops": ["yum", "apt", "dnf", "pkg"], "cor": "apt"},
    {"tema": "Paquetes", "q": "¿Qué gestor usa Red Hat moderno?", "ops": ["apt", "dnf", "pacman", "rpm"], "cor": "dnf"},
    {"tema": "Paquetes", "q": "¿Qué hace 'apt update'?", "ops": ["Instala", "Actualiza lista repos", "Borra", "Kernel"], "cor": "Actualiza lista repos"},
    {"tema": "Paquetes", "q": "¿Cómo instalas 'vim' con dnf?", "ops": ["dnf get vim", "dnf install vim", "dnf add vim", "dnf -i vim"], "cor": "dnf install vim"},
    {"tema": "Paquetes", "q": "¿Qué comando borra un paquete en apt?", "ops": ["apt delete", "apt remove", "apt clear", "apt del"], "cor": "apt remove"},
    {"tema": "Paquetes", "q": "¿Qué extensión usan los paquetes de Debian?", "ops": [".rpm", ".deb", ".tar", ".exe"], "cor": ".deb"},

    # 12. Fundamentos de Red (6)
    {"tema": "Red", "q": "¿Qué comando muestra la IP actual?", "ops": ["ifconfig", "ip addr", "show ip", "net"], "cor": "ip addr"},
    {"tema": "Red", "q": "¿Qué comando prueba la conexión?", "ops": ["ping", "ssh", "connect", "link"], "cor": "ping"},
    {"tema": "Red", "q": "¿Qué comando permite conexión remota?", "ops": ["telnet", "ssh", "ftp", "rlogin"], "cor": "ssh"},
    {"tema": "Red", "q": "¿En qué archivo están los DNS?", "ops": ["/etc/hosts", "/etc/resolv.conf", "/etc/dns", "/var/dns"], "cor": "/etc/resolv.conf"},
    {"tema": "Red", "q": "¿Qué comando rastrea la ruta?", "ops": ["traceroute", "ping", "path", "ip trace"], "cor": "traceroute"},
    {"tema": "Red", "q": "¿Qué archivo local mapea IPs a nombres?", "ops": ["/etc/dns", "/etc/hosts", "/etc/networks", "/etc/ip"], "cor": "/etc/hosts"},

    # 13. Conceptos Linux (7)
    {"tema": "Conceptos", "q": "¿Cuál es el núcleo del sistema?", "ops": ["Shell", "Bash", "Kernel", "Core"], "cor": "Kernel"},
    {"tema": "Conceptos", "q": "¿Quién creó Linux?", "ops": ["Bill Gates", "Linus Torvalds", "Richard Stallman", "Steve Jobs"], "cor": "Linus Torvalds"},
    {"tema": "Conceptos", "q": "¿Qué es Bash?", "ops": ["Juego", "Distro", "Shell", "Hardware"], "cor": "Shell"},
    {"tema": "Conceptos", "q": "¿Qué significa GPL?", "ops": ["General Public License", "Get Public Linux", "Global Password", "General Log"], "cor": "General Public License"},
    {"tema": "Conceptos", "q": "¿Cuál es una distribución basada en Debian?", "ops": ["CentOS", "Ubuntu", "Fedora", "Arch"], "cor": "Ubuntu"},
    {"tema": "Conceptos", "q": "¿Qué es el Software Libre?", "ops": ["Solo gratis", "Libertad usuario", "No copyright", "Solo Linux"], "cor": "Libertad usuario"},
    {"tema": "Conceptos", "q": "¿Cómo se llama el superusuario?", "ops": ["admin", "root", "super", "system"], "cor": "root"}
]

# --- LÓGICA ---
if 'paso' not in st.session_state:
    st.session_state.update({'paso': 0, 'puntos': 0, 'fallos': [], 'aciertos': [], 'final': False})

def reiniciar():
    st.session_state.update({'paso': 0, 'puntos': 0, 'fallos': [], 'aciertos': [], 'final': False})
    st.rerun()

st.title("🐧Examen Repaso Linux")

if not st.session_state.final:
    p = banco_preguntas[st.session_state.paso]
    st.progress((st.session_state.paso) / 80)
    st.write(f"Pregunta **{st.session_state.paso + 1}** de 80")
    
    with st.container(border=True):
        st.caption(f"Tema: {p['tema']}")
        st.subheader(p['q'])
        
        with st.form(key=f"form_{st.session_state.paso}"):
            ans = st.radio("Elige una:", p['ops'], label_visibility="collapsed")
            if st.form_submit_button("Siguiente"):
                res_data = {'q': p['q'], 'tu': ans, 'cor': p['cor'], 'tema': p['tema']}
                if ans == p['cor']:
                    st.session_state.puntos += 1
                    st.session_state.aciertos.append(res_data)
                else:
                    st.session_state.fallos.append(res_data)
                
                if st.session_state.paso < 79:
                    st.session_state.paso += 1
                else:
                    st.session_state.final = True
                st.rerun()
else:
    st.header("🏁 Resultados Finales")
    nota = (st.session_state.puntos / 80) * 100
    st.metric("Puntuación Total", f"{nota:.1f}%", f"{st.session_state.puntos}/80 correctas")

    tab1, tab2 = st.tabs(["✅ Preguntas Acertadas", "❌ Preguntas Falladas"])

    with tab1:
        if st.session_state.aciertos:
            st.success(f"¡Dominas estas {len(st.session_state.aciertos)} preguntas!")
            for a in st.session_state.aciertos:
                with st.expander(f"✔️ {a['q']}"):
                    st.write(f"**Tema:** {a['tema']}")
                    st.write(f"**Tu respuesta:** :green[{a['tu']}] (Correcta)")
        else:
            st.write("Aún no tienes aciertos. ¡Sigue practicando!")

    with tab2:
        if st.session_state.fallos:
            st.error(f"Debes repasar estas {len(st.session_state.fallos)} preguntas:")
            for f in st.session_state.fallos:
                with st.expander(f"⚠️ {f['q']}"):
                    st.write(f"**Tema:** {f['tema']}")
                    st.write(f"**Tu respuesta:** :red[{f['tu']}]")
                    st.write(f"**Respuesta correcta:** :green[{f['cor']}]")
        else:
            st.balloons()
            st.success("¡Increíble! No fallaste ni una sola pregunta.")
    
    st.divider()
    st.button("Reiniciar Examen 🔄", on_click=reiniciar)