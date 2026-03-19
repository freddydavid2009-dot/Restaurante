import streamlit as st

if 'lista_platos' not in st.session_state:
    st.session_state.lista_platos = ["Bandeja Paisa", "Ajiaco"]
if 'cola_pendientes' not in st.session_state:
    st.session_state.cola_pendientes = [] 
if 'resenas_validas' not in st.session_state:
    st.session_state.resenas_validas = []

import streamlit as st

tab1, tab2, tab3, tab4 = st.tabs([
    "Inicio", 
    "Platos", 
    "Quiénes Somos", 
    "Ubicación"
])

with tab1:
    
    st.title(":orange[Restaurante Atardecer]")
    st.subheader(":gray[Lo mejor de la comida tradicional payanesa]");
    st.image("image.jpg", caption=None, width="content", use_column_width=None, clamp=False, channels="RGB", output_format="auto", use_container_width=None, link=None)

with tab2:
    st.header("Nuestra Carta")
    
    for plato in st.session_state.lista_platos:
        st.write(f"- {plato}")
    
with tab3:
    
    st.header("Restaurante Atardecer, eventos y momentos especiales")
    st.write("Disfruta de la mejor vista y sabor.")
    st.image("images.jpg", caption=None, width="content", use_column_width=None, clamp=False, channels="RGB", output_format="auto", use_container_width=None, link=None)

    
with tab4:
        
    st.subheader(":gray[Encuentranos aqui]");
    st.image("map.jpg", caption=None, width="content", use_column_width=None, clamp=False, channels="RGB", output_format="auto", use_container_width=None, link=None)


rol = st.sidebar.radio("Ir a:", ["Inicio", "Administrador", "Cliente", "Chef"])

if rol == "Administrador":
    st.header("Panel de Administración")
    tab_menu, tab_validar = st.tabs(["Gestionar Platos", "Validar Reseñas"])
    
    with tab_menu:
        nuevo = st.text_input("Nombre del plato:")
        if st.button("Agregar al Menu"):
            st.session_state.lista_platos.append(nuevo)
            st.success(f"{nuevo} agregado al menú.")
            
    with tab_validar:
        st.subheader("Cola de reseñas por revisar")
        if not st.session_state.cola_pendientes:
            st.info("No hay reseñas pendientes.")
        else:
            
            for i, r in enumerate(st.session_state.cola_pendientes):
                st.write(f"**Plato:** {r['plato']} | **Nota:** {r['puntos']}⭐")
                st.write(f"Comentario: {r['comentario']}")
                
                col1, col2 = st.columns(2)
                if col1.button(f"Validar #{i}", key=f"v{i}"):
                    st.session_state.resenas_validas.append(r)
                    st.session_state.cola_pendientes.pop(i)
                    st.rerun()
                if col2.button(f"Desechar #{i}", key=f"d{i}"):
                    st.session_state.cola_pendientes.pop(i)
                    st.rerun()

elif rol == "Cliente":
    st.header("Sección del Cliente")
    plato = st.selectbox("Selecciona un plato para calificar:", st.session_state.lista_platos)
    nota = st.select_slider("Calificación:", options=[1, 2, 3, 4, 5])
    comentario = st.text_input("Tu comentario:")
    
    if st.button("Enviar Reseña"):
        nueva_resena = {"plato": plato, "puntos": nota, "comentario": comentario}
        st.session_state.cola_pendientes.append(nueva_resena)
        st.success("Enviado. Esperando validación del Admin.")

elif rol == "Chef":
    st.header("Panel del Chef")
    st.subheader("Reseñas Validadas")
    if not st.session_state.resenas_validas:
        st.write("Aún no hay reseñas aprobadas.")
    else:
        for r in st.session_state.resenas_validas:
            st.success(f"👍 {r['plato']}: {r['puntos']} estrellas - '{r['comentario']}'")
