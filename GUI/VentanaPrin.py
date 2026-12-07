import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
from datetime import datetime

sys.path.append(
    os.path.dirname(
        os.path.dirname(
            os.path.abspath(__file__)
        )
    )
)
from DAO.PersonaDAO import PersonaDAO
from DAO.LibroDAO import LibroDAO
from DAO.PrestamoDAO import PrestamoDAO


class VentanaPersonas:
    def __init__(self, ventana_padre):
        self.ventana = tk.Toplevel(ventana_padre)
        self.ventana.title("Registro de Docentes y Estudiantes")
        self.ventana.geometry("1000x700")

        # Contenedor de pestanas
        self.notebook = ttk.Notebook(self.ventana)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Creamos dos Frames (uno por cada pestana)
        self.tab_docentes = tk.Frame(self.notebook)
        self.tab_estudiantes = tk.Frame(self.notebook)
       

        self.notebook.add(self.tab_docentes, text="Docentes")
        self.notebook.add(self.tab_estudiantes, text="Estudiantes")

        # Llamamos a los metodos para que dibujen cada pestana
        self.armar_tab_docentes()
        self.armar_tab_estudiantes()

    #====================================================================================================
    #====================================================================================================    

    def armar_tab_docentes(self):

        frame_form = tk.LabelFrame(self.tab_docentes, text="Datos del Docente", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

        # --- FILA 0: Nombre y Apellido ---
        tk.Label(frame_form, text="Nombre:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_nom_doce = tk.Entry(frame_form, width=22)
        self.txt_nom_doce.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Apellido:").grid(row=0, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_apelli_doce = tk.Entry(frame_form, width=22)
        self.txt_apelli_doce.grid(row=0, column=3, padx=10, pady=5)

        # --- FILA 1: Cedula y Nacionalidad ---
        tk.Label(frame_form, text="Cedula:").grid(row=1, column=0, sticky="w", pady=5)
        self.txt_cedu_doce = tk.Entry(frame_form, width=22)
        self.txt_cedu_doce.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Nacionalidad:").grid(row=1, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_nacio_doce = tk.Entry(frame_form, width=22)
        self.txt_nacio_doce.grid(row=1, column=3, padx=10, pady=5)

        # --- FILA 2: Carrera y Estado Civil ---
        tk.Label(frame_form, text="Carrera:").grid(row=2, column=0, sticky="w", pady=5)
        self.cmb_carrera_doc = ttk.Combobox(frame_form, values=["Secretariado", "TI", "Criminologia","Odontolia",
                                                               "Big Data"], state="readonly", width=19)
        self.cmb_carrera_doc.set("Secretariado")
        self.cmb_carrera_doc.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Estado Civil:").grid(row=2, column=2, sticky="w", padx=(15, 0), pady=5)
        self.cmb_estadoCivil_doc = ttk.Combobox(frame_form,values=["Soltero","Casado"],state="readonly",width=19)
        self.cmb_estadoCivil_doc.set("Soltero")
        self.cmb_estadoCivil_doc.grid(row=2 ,column=3, padx=10, pady=5)

        # --- FILA 3: Ano de Ingreso y Fecha de Nacimiento ---
        tk.Label(frame_form, text="Anio de Ingreso:").grid(row=3, column=0, sticky="w", pady=5)
        self.txt_anio_doce = tk.Entry(frame_form, width=22)
        self.txt_anio_doce.grid(row=3, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Fecha de Nacimiento:").grid(row=3, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_fecha_nac_doce = tk.Entry(frame_form, width=22)
        self.txt_fecha_nac_doce.grid(row=3, column=3, padx=10, pady=5)

        # --- FILA 4: Telefono y Correo ---
        tk.Label(frame_form, text="Telefono:").grid(row=4, column=0, sticky="w", pady=5)
        self.txt_tel_doce = tk.Entry(frame_form, width=22)
        self.txt_tel_doce.grid(row=4, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Correo:").grid(row=4, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_correo_doce = tk.Entry(frame_form, width=22)
        self.txt_correo_doce.grid(row=4, column=3, padx=10, pady=5)
        
        
        ##aqui va la parte de botones
        frame_botones = tk.Frame(self.tab_docentes)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Guardar", width=12, command=self.guardar_docente).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_docente).pack(side="left", padx=5)

        # Tabla Docentes
        columnas = ("nombre", "cedula", "carrera","correo","perfil")
        self.tabla_doc = ttk.Treeview(self.tab_docentes, columns=columnas, show="headings")
        self.tabla_doc.heading("nombre", text="Nombre")
        self.tabla_doc.heading("cedula", text="cedula")
        self.tabla_doc.heading("carrera", text="Carrera")
        self.tabla_doc.heading("correo", text="Correo")
        self.tabla_doc.heading("perfil", text="Perfil")
        self.tabla_doc.pack(fill="both", expand=True, padx=15, pady=10)
        
        self.cargar_docentes()

    #====================================================================================================
    #====================================================================================================    

    def armar_tab_estudiantes(self):
        frame_form = tk.LabelFrame(self.tab_estudiantes, text="Datos del Estudiante", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

       # --- FILA 0: Nombre y Apellido ---
        tk.Label(frame_form, text="Nombre:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_nom_estu = tk.Entry(frame_form, width=22)
        self.txt_nom_estu.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Apellido:").grid(row=0, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_apelli_estu = tk.Entry(frame_form, width=22)
        self.txt_apelli_estu.grid(row=0, column=3, padx=10, pady=5)

        # --- FILA 1: Cedula y Nacionalidad ---
        tk.Label(frame_form, text="Cedula:").grid(row=1, column=0, sticky="w", pady=5)
        self.txt_cedu_estu = tk.Entry(frame_form, width=22)
        self.txt_cedu_estu.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Nacionalidad:").grid(row=1, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_nacio_estu = tk.Entry(frame_form, width=22)
        self.txt_nacio_estu.grid(row=1, column=3, padx=10, pady=5)

        # --- FILA 2: Carrera y Estado Civil ---
        tk.Label(frame_form, text="Carrera:").grid(row=2, column=0, sticky="w", pady=5)
        self.cmb_carrera_estu = ttk.Combobox(frame_form, values=["Secretariado", "TI", "Criminologia","Odontolia",
                                                               "Big Data"], state="readonly", width=19)
        self.cmb_carrera_estu.set("Secretariado")
        self.cmb_carrera_estu.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Estado Civil:").grid(row=2, column=2, sticky="w", padx=(15, 0), pady=5)
        self.cmb_estadoCivil_est = ttk.Combobox(frame_form,values=["Soltero","Casado"],state="readonly",width=19)
        self.cmb_estadoCivil_estu.set("Soltero")
        self.cmb_estadoCivil_est.grid(row=2 ,column=3, padx=10, pady=5)

        # --- FILA 3: Ano de Ingreso y Fecha de Nacimiento ---
        tk.Label(frame_form, text="Anio de Ingreso:").grid(row=3, column=0, sticky="w", pady=5)
        self.txt_anio_estu = tk.Entry(frame_form, width=22)
        self.txt_anio_estu.grid(row=3, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Fecha de Nacimiento:").grid(row=3, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_fecha_nac_estu = tk.Entry(frame_form, width=22)
        self.txt_fecha_nac_estu.grid(row=3, column=3, padx=10, pady=5)

        # --- FILA 4: Telefono y Correo ---
        tk.Label(frame_form, text="Telefono:").grid(row=4, column=0, sticky="w", pady=5)
        self.txt_tel_estu = tk.Entry(frame_form, width=22)
        self.txt_tel_estu.grid(row=4, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Correo:").grid(row=4, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_correo_estu = tk.Entry(frame_form, width=22)
        self.txt_correo_estu.grid(row=4, column=3, padx=10, pady=5)


        frame_botones = tk.Frame(self.tab_estudiantes)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Guardar", width=12, command=self.guardar_estudiante).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_estudiante).pack(side="left", padx=5)

        # Tabla Estudiantes
        columnas = ("nombre", "cedula", "carrera","correo","perfil")
        self.tabla_est = ttk.Treeview(self.tab_estudiantes, columns=columnas, show="headings")
        self.tabla_est.heading("nombre", text="Nombre")
        self.tabla_est.heading("cedula", text="cedula")
        self.tabla_est.heading("carrera", text="Carrera")
        self.tabla_est.heading("correo", text="Correo")
        self.tabla_est.heading("perfil", text="Perfil") 
        self.tabla_est.pack(fill="both", expand=True, padx=15, pady=10)
        

        
#====================================================================================================
#====================================================================================================
    def guardar_docente(self):
        anio = self.txt_anio_doce.get().strip()
        fecha_ingreso = f"{anio}-01-01" if len(anio)== 4 and anio.isdigit() else anio
        
        ok =PersonaDAO.insertar_persona(
            self.txt_cedu_doce.get().strip(),
            self.txt_nom_doce.get().strip(),
            self.txt_apelli_doce.get().strip(),
            self.txt_nacio_doce.get().strip(),
            self.cmb_carrera_doc.get().strip(),
            self.cmb_estadoCivil_doc.get().strip(),
            fecha_ingreso,
            self.txt_fecha_nac_doce.get().strip(),
            self.txt_tel_doce.get().strip(),
            self.txt_correo_doce.get().strip(),
            "Docente"
        )
        if ok:
            messagebox.showinfo("Exito", "Docente registrado correctamente")
            self.limpiar_docente()
            self.cargar_docentes()
        else:
            messagebox.showerror("Error", "Error al registrar docente")
            
    def cargar_docentes(self):
        self.tabla_doc.delete(*self.tabla_doc.get_children())
        datos = PersonaDAO.consultar_personas()
        print("Datos desde SQL:", datos) 
        for p in datos:
            self.tabla_doc.insert("", "end", values=(f"{p[1]} {p[2]}", p[0], p[4], p[9], p[10]))

    def limpiar_docente(self):
        self.txt_cedu_doce.delete(0, tk.END)
        self.txt_nom_doce.delete(0, tk.END)
        self.txt_apelli_doce.delete(0, tk.END)
        self.txt_nacio_doce.delete(0, tk.END)
        self.cmb_carrera_doc.set("Secretariado")
        self.cmb_estadoCivil_doc.set("Soltero")
        self.txt_fecha_nac_doce.delete(0, tk.END)
        self.txt_tel_doce.delete(0, tk.END)
        self.txt_correo_doce.delete(0, tk.END)

#====================================================================================================
#====================================================================================================
    
    def guardar_estudiante(self):
        anio = self.txt_anio_estu.get().strip()
        fecha_ingreso = f"{anio}-01-01" if len(anio) == 4 and anio.isdigit() else anio

        #Validación del formato del año.

        try:

            datetime.strptime(
                self.txt_fecha_nac_estu.get().strip(),
                "%Y-%m-%d"
            )

        except ValueError:

            messagebox.showerror(
                "Error",
                "La fecha de nacimiento debe tener formato AAAA-MM-DD."
            )
            return

        ok = PersonaDAO.insertar_persona(
            self.txt_cedu_estu.get().strip(),
            self.txt_nom_estu.get().strip(),
            self.txt_apelli_estu.get().strip(),
            self.txt_nacio_estu.get().strip(),
            self.cmb_carrera_estu.get(),
            self.cmb_estadoCivil_est.get(),
            fecha_ingreso,
            self.txt_fecha_nac_estu.get().strip(),
            self.txt_tel_estu.get().strip(),
            self.txt_correo_estu.get().strip(),
            "Estudiante"
        )
        if ok:
            messagebox.showinfo("Listo", "Estudiante guardado.")
            self.limpiar_estudiante()
            self.cargar_estudiantes()
        else:
            messagebox.showerror("Error", "No se pudo guardar (revisa la consola y formato de fecha AAAA-MM-DD).")
            
    def cargar_estudiantes(self):
        self.tabla_estu.delete(*self.tabla_estu.get_children())
        datos = PersonaDAO.consultar_personas()
        print("Datos desde SQL:", datos)
        for p in datos:
            self.tabla_estu.insert("", "end", values=(f"{p[1]} {p[2]}", p[0], p[4], p[9], p[10]))

    def limpiar_estudiante(self):
        self.txt_cedu_estu.delete(0, tk.END)
        self.txt_nom_estu.delete(0, tk.END)
        self.txt_apelli_estu.delete(0, tk.END)
        self.txt_nacio_estu.delete(0, tk.END)
        self.cmb_carrera_estu.set("Secretariado")
        self.cmb_estadoCivil_est.set("Soltero")
        self.txt_fecha_nac_estu.delete(0, tk.END)
        self.txt_tel_estu.delete(0, tk.END)
        self.txt_correo_estu.delete(0, tk.END)

#====================================================================================================
#====================================================================================================        

class VentanaLibro:
    def __init__(self, ventana_padre):
        self.ventana = tk.Toplevel(ventana_padre)
        self.ventana.title("Registro de Libros")
        self.ventana.geometry("1000x700")

        # Contenedor de pestanas
        self.notebook = ttk.Notebook(self.ventana)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)

        # Pestana de Libros
        self.tab_libro = tk.Frame(self.notebook)
        self.notebook.add(self.tab_libro, text="Libros")

        #prestana de inactivar
        self.tab_inactivar = tk.Frame(self.notebook)
        self.notebook.add(self.tab_inactivar,text="Inactivar")

        # Dibujamos el contenido
        self.armar_tab_libro()
        self.armar_tab_inactivar()

    #====================================================================================================
    #====================================================================================================    

    def armar_tab_libro(self):
        frame_form = tk.LabelFrame(self.tab_libro, text="Datos del Libro", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

        # --- FILA 0: Nombre del libro y Codigo ---
        tk.Label(frame_form, text="Nombre del Libro:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_nom_lib = tk.Entry(frame_form, width=22)
        self.txt_nom_lib.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Codigo:").grid(row=0, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_cod_lib = tk.Entry(frame_form, width=22)
        self.txt_cod_lib.grid(row=0, column=3, padx=10, pady=5)

        # --- FILA 1: ISBN y Autor ---
        tk.Label(frame_form, text="ISBN:").grid(row=1, column=0, sticky="w", pady=5)
        self.txt_isbn_lib = tk.Entry(frame_form, width=22)
        self.txt_isbn_lib.grid(row=1, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Autor:").grid(row=1, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_autor_lib = tk.Entry(frame_form, width=22)
        self.txt_autor_lib.grid(row=1, column=3, padx=10, pady=5)

        # --- FILA 2: Edicion y Anio de Publicacion ---
        tk.Label(frame_form, text="Edicion:").grid(row=2, column=0, sticky="w", pady=5)
        self.txt_edicion_lib = tk.Entry(frame_form, width=22)
        self.txt_edicion_lib.grid(row=2, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Anio Publicacion:").grid(row=2, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_anio_lib = tk.Entry(frame_form, width=22)
        self.txt_anio_lib.grid(row=2, column=3, padx=10, pady=5)

        # --- FILA 3: Estado ---
        tk.Label(frame_form, text="Condicion:").grid(row=3, column=0, sticky="w", pady=5)
        self.cmb_condicion_lib = ttk.Combobox(frame_form, values=["Bueno", "Regular", "Deteriorado"], state="readonly", width=19)
        self.cmb_condicion_lib.set("Bueno")
        self.cmb_condicion_lib.grid(row=3, column=1, padx=10, pady=5)
         
        # --- Botones ---
        frame_botones = tk.Frame(self.tab_libro)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Guardar", width=12, command=self.guardar_libro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_libro).pack(side="left", padx=5)

        # --- Tabla Libros ---
        columnas = ("nombre", "codigo", "autor", "estado","prestamos")
        self.tabla_lib = ttk.Treeview(self.tab_libro, columns=columnas, show="headings")
        self.tabla_lib.heading("nombre", text="Nombre de Libro")
        self.tabla_lib.heading("codigo", text="Codigo")
        self.tabla_lib.heading("autor", text="Autor")
        self.tabla_lib.heading("estado", text="Estado")
        self.tabla_lib
        self.tabla_lib.pack(fill="both", expand=True, padx=15, pady=10)
        self.cargar_libros()

    # --- Metodos de accion ---
    def guardar_libro(self):
        if not self.txt_nom_lib.get().strip() or not self.txt_cod_lib.get().strip():
            messagebox.showwarning("Atencion", "Complete el nombre y codigo del libro", parent=self.ventana)
            return
        pass

    def limpiar_libro(self):
        self.txt_nom_lib.delete(0, tk.END)
        self.txt_cod_lib.delete(0, tk.END)
        self.txt_isbn_lib.delete(0, tk.END)
        self.txt_autor_lib.delete(0, tk.END)
        self.txt_edicion_lib.delete(0, tk.END)
        self.txt_anio_lib.delete(0, tk.END)
        self.cmb_estado_lib.set("Selecionar")

    #====================================================================================================
    #inactivar
    #====================================================================================================

    def armar_tab_inactivar(self):

        frame_form = tk.LabelFrame(self.tab_inactivar, text="Inactivar", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_form, text="Digite Cedula del Docente:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_dev_doce = tk.Entry(frame_form, width=22)
        self.txt_dev_doce.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Codigo del libro:").grid(row=0, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_dev_lib = tk.Entry(frame_form, width=22)
        self.txt_dev_lib.grid(row=0, column=3, padx=10, pady=5)

         # --- Botones ---
        frame_botones = tk.Frame(self.tab_inactivar)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Inactivar", width=12, command=self.inactivar_libro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.restaurar_libro).pack(side="left", padx=5)

        # --- Tabla Libros ---
        columnas = ("Cedula Docente", "codigo")
        self.tabla_inac = ttk.Treeview(self.tab_libro, columns=columnas, show="headings")
        self.tabla_inac.heading("Cedula docente", text="Cedula Docente")
        self.tabla_inac.heading("codigo", text="Codigo")
        self.tabla_inac.pack(fill="both", expand=True, padx=15, pady=10)
        self.cargar_inactivos()

    def guardar_libro(self):
        codigo = self.txt_cod_lib.get().strip()
        nombre = self.txt_nom_lib.get().strip()
        if not nombre or not codigo:
            messagebox.showwarning("Atencion", "Complete el nombre y codigo del libro", parent=self.ventana)
            return

        ok = LibroDAO.insertar_libro(
            codigo,
            nombre,
            self.txt_isbn_lib.get().strip(),
            self.txt_autor_lib.get().strip(),
            self.txt_edicion_lib.get().strip(),
            self.txt_anio_lib.get().strip(),
            "Disponible",
            self.cmb_condicion_lib.get()
        )
        if ok:
            messagebox.showinfo("Listo", "Libro guardado.", parent=self.ventana)
            self.limpiar_libro()
            self.cargar_libros()
        else:
            messagebox.showerror("Error", "No se pudo guardar el libro (revisa la consola).", parent=self.ventana)
            
            
    def cargar_libros(self):
        self.tabla_lib.delete(*self.tabla_lib.get_children())
        for l in LibroDAO.consultar_libros():
            self.tabla_lib.insert("", "end", values=(l.Nombre, l.CodigoLibro, l.Autor, l.Estado, l.Condicion))
        

    def limpiar_libro(self):
        self.txt_nom_lib.delete(0, tk.END)
        self.txt_cod_lib.delete(0, tk.END)
        self.txt_isbn_lib.delete(0, tk.END)
        self.txt_autor_lib.delete(0, tk.END)
        self.txt_edicion_lib.delete(0, tk.END)
        self.txt_anio_lib.delete(0, tk.END)
        self.cmb_condicion_lib.set("Bueno")
        
    def inactivar_libro(self):
        codigo = self.txt_dev_lib.get().strip()
        if not codigo:
            messagebox.showwarning("Atencion", "Digite el codigo del libro", parent=self.ventana)
            return
        
        if LibroDAO.inactivar_libro(codigo):
            messagebox.showinfo("Listo", "Libro inactivado.", parent=self.ventana)
            self.limpiar_inactivar()
            self.cargar_libros()
            self.cargar_inactivos()
        else:
            messagebox.showerror("Error", "No se pudo inactivar el libro", parent=self.ventana)
            
    def cargar_inactivos(self):
        self.tabla_inac.delete(*self.tabla_inac.get_children())
        for l in LibroDAO.consultar_libros():
            if str(l.estado).lower() == "inactivo":
                self.tabla_inac.insert("", "end", values=(l.CodigoLibro, l.Nombre))
                
    def limpiar_inactivar(self):
        self.txt_dev_lib.delete(0, tk.END)
        self.txt_dev_doce.delete(0, tk.END)
        
    def restaurar_libro(self):
        codigo = self.txt_dev_lib.get().strip()
        if not codigo:
            messagebox.showwarning("Atencion", "Digite el codigo del libro a restaurar", parent=self.ventana)
            return

        if LibroDAO.restaurar_libro(codigo):
            messagebox.showinfo("Listo", "Libro restaurado a Disponible.", parent=self.ventana)
            self.limpiar_inactivar()
            self.cargar_libros()
            self.cargar_inactivos()
        else:
            messagebox.showerror("Error", "No se pudo restaurar el libro.", parent=self.ventana)

#====================================================================================================
#Ventana de prestamos y devoluciones
#====================================================================================================

class VentanaPrestamo:
    def __init__(self,ventana_padre):
        self.ventana = tk.Toplevel(ventana_padre)
        self.ventana.title("Registro de Prestamos y Devoluciones")
        self.ventana.geometry("1000x700")

        # Contenedor de pestanas
        self.notebook = ttk.Notebook(self.ventana)
        self.notebook.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Pestaña de Libros
        self.tab_prestamo = tk.Frame(self.notebook)
        self.tab_devolucion = tk.Frame(self.notebook)

        self.notebook.add(self.tab_prestamo, text="Prestamos")
        self.notebook.add(self.tab_devolucion, text="Devoluciones")

        #dibujamos la tabla
        self.armar_tab_prestamo()
        self.armar_tab_devoluciones() 
    #====================================================================================================
    #prestamos
    #====================================================================================================
    def armar_tab_prestamo(self):

        frame_form = tk.LabelFrame(self.tab_prestamo, text="Prestamos de Libros", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)
        
        # --- FILA 0:Codigo y cedula de la pesona ---
        tk.Label(frame_form, text="Codigo del libro:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_cod_presta = tk.Entry(frame_form, width=22)
        self.txt_cod_presta.grid(row=0, column=1, padx=10, pady=5)
        
        tk.Label(frame_form, text="Digite su cedula:").grid(row=0, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_ced_presta = tk.Entry(frame_form, width=22)
        self.txt_ced_presta.grid(row=0, column=3, padx=10, pady=5)
        
        # --- dias a prestar ---
        tk.Label(frame_form, text="Dias a prestar:").grid(row=1, column=0, sticky="w", pady=5)
        self.cmb_dias_presta = ttk.Combobox(
            frame_form,
            values=[str(i) for i in range(1, 16)],
            state="readonly",
            width=19
        )
        self.cmb_dias_presta.set("1")
        self.cmb_dias_presta.grid(row=1, column=1, padx=10, pady=5)
                
         # --- Botones ---
        frame_botones = tk.Frame(self.tab_prestamo)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Prestar", width=12, command=self.guardar_prestamo).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_prestamo).pack(side="left", padx=5)

        # --- Tabla Libros ---
        columnas = ("Codigo Libro", "Cedula", "Fecha Limite", "Estado")
        self.tabla_presta = ttk.Treeview(self.tab_prestamo, columns=columnas, show="headings")
        self.tabla_presta.heading("Codigo Libro", text="Codigo Libro")
        self.tabla_presta.heading("Cedula", text="Cedula")
        self.tabla_presta.heading("Fecha Limite", text="Fecha Limite")
        self.tabla_presta.heading("Estado", text="Estado")
        self.tabla_presta.pack(fill="both", expand=True, padx=15, pady=10)
        
        self.cargar_prestamos()

    # --- Metodos de accion ---
    def guardar_prestamo(self):
        from datetime import date, timedelta
        codigo = self.txt_cod_presta.get().strip()
        cedula = self.txt_ced_presta.get().strip()

        if not codigo or not cedula:
            messagebox.showwarning("Atencion", "Complete el codigo y cedula", parent=self.ventana)
            return

        dias = int(self.cmb_dias_presta.get())
        fecha_registro = date.today()
        fecha_devolucion = fecha_registro + timedelta(days=dias)

        ok = PrestamoDAO.registrar_prestamo(cedula, codigo, fecha_registro, fecha_devolucion)

        if ok:
            messagebox.showinfo("Listo", f"Prestamo registrado hasta {fecha_devolucion}", parent=self.ventana)
            self.limpiar_prestamo()
            self.cargar_prestamos()
            self.cargar_devoluciones()
        else:
            messagebox.showerror(
                "Error",
                "No se pudo registrar el prestamo (verificar que el libro este disponible y la cedula exista).",
                parent=self.ventana
            )
            
    def cargar_prestamos(self):       
        self.tabla_presta.delete(*self.tabla_presta.get_children())
        for p in PrestamoDAO.consultar_prestamos():
            estado = "Devuelto" if p.FechaRealDevolucion else "Prestado"
            self.tabla_presta.insert("", "end", values=(p.CodigoLibro, p.IdPersona, p.FechaDevolucion, estado))     
         
           
    def limpiar_prestamo(self):
        self.txt_cod_presta.delete(0, tk.END)
        self.txt_ced_presta.delete(0, tk.END)
        self.cmb_dias_presta.set("1")


    #====================================================================================================   
    # devoluciones 
    #====================================================================================================
    def armar_tab_devoluciones(self):
        
        frame_form = tk.LabelFrame(self.tab_devolucion, text="Devoluciones", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_form, text="Cedula de la persona:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_ced_dev = tk.Entry(frame_form, width=22)
        self.txt_ced_dev.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Codigo de libro:").grid(row=0, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_lib_dev = tk.Entry(frame_form, width=22)
        self.txt_lib_dev.grid(row=0, column=3, padx=10, pady=5)

        frame_botones = tk.Frame(self.tab_devolucion)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Devolver", width=12, command=self.guardar_devolucion).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_devolucion).pack(side="left", padx=5)

        columnas = ("Cedula persona", "Codigo libro", "Fecha Devolucion", "Multa")
        self.tabla_devolucion = ttk.Treeview(self.tab_devolucion, columns=columnas, show="headings")
        self.tabla_devolucion.heading("Cedula persona", text="Cedula persona")
        self.tabla_devolucion.heading("Codigo libro", text="Codigo libro")
        self.tabla_devolucion.heading("Fecha Devolucion", text="Fecha Devolucion")
        self.tabla_devolucion.heading("Multa", text="Multa")
        self.tabla_devolucion.pack(fill="both", expand=True, padx=15, pady=10)

        self.cargar_devoluciones()

    def guardar_devolucion(self):
        from datetime import date, timedelta
        cedula = self.txt_ced_dev.get().strip()
        codigo = self.txt_lib_dev.get().strip()

        if not cedula or not codigo:
            messagebox.showwarning("Atencion", "Complete la cedula y codigo del libro", parent=self.ventana)
            return

        id_prestamo = None
        for p in PrestamoDAO.consultar_prestamos():
            if (
                str(p.IdPersona).strip() == cedula
                and str(p.CodigoLibro).strip() == codigo
                and p.FechaRealDevolucion is None
            ):
                id_prestamo = p.IdPrestamo
                break

        if id_prestamo is None:
            messagebox.showerror("Error", "No se encontro un prestamo activo con esa cedula y codigo.", parent=self.ventana)
            return

        multa = PrestamoDAO.registrar_devolucion(id_prestamo)
        if multa is not None:
            msg = "Devolucion registrada sin multa." if multa == 0 else f"Devolucion registrada. Multa por retraso: ₡{multa}"
            messagebox.showinfo("Listo", msg, parent=self.ventana)
            self.limpiar_devolucion()
            self.cargar_prestamos()
            self.cargar_devoluciones()
        else:
            messagebox.showerror("Error", "No se pudo registrar la devolucion.", parent=self.ventana)

    def cargar_devoluciones(self):
        self.tabla_devolucion.delete(*self.tabla_devolucion.get_children())
        for p in PrestamoDAO.consultar_prestamos():
            if p.FechaRealDevolucion is not None:
                self.tabla_devolucion.insert(
                    "",
                    "end",
                    values=(p.IdPersona, p.CodigoLibro, p.FechaRealDevolucion, f"₡{p.Multa}")
                )

    def limpiar_devolucion(self):
        self.txt_ced_dev.delete(0, tk.END)
        self.txt_lib_dev.delete(0, tk.END)

#====================================================================================================
#====================================================================================================



#====================================================================================================
# Ventana Acerca de
#====================================================================================================

def ventana_acerca_de(root):
    ventana = tk.Toplevel(root)
    ventana.title("Acerca de")
    ventana.geometry("450x350")
    ventana.resizable(False, False)

    tk.Label(
        ventana,
        text="Sistema de Biblioteca",
        font=("Arial", 25, "bold")
    ).pack(pady=20)

    tk.Label(
        ventana,
        text="Sistema para la gestion de una biblioteca",
        font=("Arial", 14)
    ).pack(pady=5)

    tk.Label(
        ventana,
        text="Registro de docentes y estudiantes\n"
             "Registro y control de libros\n"
             "Prestamos y devoluciones",
        font=("Arial", 16),
        justify="center"
    ).pack(pady=15)

    tk.Label(
        ventana,
        text="Desarrollado por:",
        font=("Arial", 14, "bold")
    ).pack()

    tk.Label(
        ventana,
        text="Emerson Noel Hernandez Manzanares",
        font=("Arial", 14 , "bold")
    ).pack(pady=5)

    tk.Label(
        ventana,
        text="Oliver Sebastian Naranjo Ramirez",
        font=("Arial", 14 , "bold")
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="Cerrar",
        width=14,
        command=ventana.destroy
    ).pack(pady=15)


# Prueba rapida individual
if __name__ == "__main__":
    root = tk.Tk()
    root.title("Menu Principal - Biblioteca")
    root.geometry("500x420")

    tk.Label(root, text="Sistema de Biblioteca", font=("Arial", 14, "bold")).pack(pady=(20, 15))

    tk.Button(root, text="REGISTRO DE DOCENTES Y ESTUDIANTES", width=35, height=2, command=lambda: VentanaPersonas(root)).pack(pady=8)
    tk.Button(root, text="REGISTRO DE LIBROS", width=35, height=2,command=lambda: VentanaLibro(root)).pack(pady=8)
    tk.Button(root, text="REGISTRO DE PRESTAMOS", width=35, height=2, command=lambda:VentanaPrestamo(root)).pack(pady=8)
    tk.Button(root, text="ACERCA DE", width=35, height=2, command=lambda: ventana_acerca_de(root)).pack(pady=8)

    root.mainloop()

