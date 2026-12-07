import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os
from datetime import datetime, date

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
from DAO.FuncionarioDAO import FuncionarioDAO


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
        tk.Button(frame_botones, text="Modificar", width=12, command=self.modificar_docente).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Eliminar", width=12, command=self.eliminar_docente).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_docente).pack(side="left", padx=5)

        # Tabla Docentes
        columnas = ("nombre", "cedula", "carrera", "correo", "perfil")
        self.tabla_doc = ttk.Treeview(self.tab_docentes, columns=columnas, show="headings")
        self.tabla_doc.heading("nombre", text="Nombre")
        self.tabla_doc.heading("cedula", text="cedula")
        self.tabla_doc.heading("carrera", text="Carrera")
        self.tabla_doc.heading("correo", text="Correo")
        self.tabla_doc.heading("perfil", text="Perfil")
        self.tabla_doc.pack(fill="both", expand=True, padx=15, pady=10)
        self.tabla_doc.bind("<<TreeviewSelect>>", self.seleccionar_docente)

        self.cargar_docentes()#Se invoca la información de docentes para ser reflejada en el GUI dentro de una solicitud.

    #====================================================================================================
    #====================================================================================================    

    #Moldeo de la tabla y su respectiva a información a mostrar en el GUI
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
        self.cmb_estadoCivil_est.set("Soltero")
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

        # Botones de la ventana.
        frame_botones = tk.Frame(self.tab_estudiantes)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Guardar", width=12, command=self.guardar_estudiante).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Modificar", width=12, command=self.modificar_estudiante).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Eliminar", width=12, command=self.eliminar_estudiante).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_estudiante).pack(side="left", padx=5)

        # Tabla Estudiantes
        columnas = ("nombre", "cedula", "carrera", "correo", "perfil")
        self.tabla_est = ttk.Treeview(self.tab_estudiantes, columns=columnas, show="headings")
        self.tabla_est.heading("nombre", text="Nombre")
        self.tabla_est.heading("cedula", text="cedula")
        self.tabla_est.heading("carrera", text="Carrera")
        self.tabla_est.heading("correo", text="Correo")
        self.tabla_est.heading("perfil", text="Perfil")
        self.tabla_est.pack(fill="both", expand=True, padx=15, pady=10)
        self.tabla_est.bind("<<TreeviewSelect>>", self.seleccionar_estudiante)

        self.cargar_estudiantes()
        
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
        datos = PersonaDAO.consultar_docentes()
        print("Datos desde SQL:", datos) 
        for p in datos:
            self.tabla_doc.insert("", "end", values=(f"{p[1]} {p[2]}", p[0], p[4], p[9], p[10]))

    def seleccionar_docente(self, event):
            seleccion = self.tabla_doc.selection()
            if not seleccion:
                return
            valores = self.tabla_doc.item(seleccion[0], "values")
            cedula = valores[1]
            p = PersonaDAO.buscar_persona(cedula)
            if not p:
                return

            self.limpiar_docente()
            self.txt_cedu_doce.insert(0, p.IdPersona)
            self.txt_nom_doce.insert(0, p.Nombre)
            self.txt_apelli_doce.insert(0, p.Apellidos)
            self.txt_nacio_doce.insert(0, p.Nacionalidad)
            self.cmb_carrera_doc.set(p.Carrera)
            self.cmb_estadoCivil_doc.set(p.EstadoCivil)
            self.txt_anio_doce.insert(0, str(p.FechaIngreso)[:4])
            self.txt_fecha_nac_doce.insert(0, str(p.FechaNacimiento))
            self.txt_tel_doce.insert(0, p.Telefono)
            self.txt_correo_doce.insert(0, p.Correo)

    def modificar_docente(self):
            cedula = self.txt_cedu_doce.get().strip()
            if not cedula:
                messagebox.showwarning("Atencion", "Seleccione un docente de la tabla", parent=self.ventana)
                return

            anio = self.txt_anio_doce.get().strip()
            fecha_ingreso = f"{anio}-01-01" if len(anio) == 4 and anio.isdigit() else anio

            ok = PersonaDAO.actualizar_persona(
                cedula,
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
                messagebox.showinfo("Exito", "Docente modificado correctamente", parent=self.ventana)
                self.limpiar_docente()
                self.cargar_docentes()
            else:
                messagebox.showerror("Error", "No se pudo modificar el docente", parent=self.ventana)

    def eliminar_docente(self):
        cedula = self.txt_cedu_doce.get().strip()
        if not cedula:
            messagebox.showwarning("Atencion", "Seleccione un docente de la tabla", parent=self.ventana)
            return

        if not messagebox.askyesno("Confirmar", f"¿Eliminar al docente con cédula {cedula}?", parent=self.ventana):
            return

        if PersonaDAO.eliminar_persona(cedula):
            messagebox.showinfo("Exito", "Docente eliminado correctamente", parent=self.ventana)
            self.limpiar_docente()
            self.cargar_docentes()
        else:
            messagebox.showerror("Error", "No se pudo eliminar (verifique si tiene préstamos asociados)", parent=self.ventana)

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
        self.tabla_est.delete(*self.tabla_est.get_children())
        datos = PersonaDAO.consultar_estudiantes()
        print("Datos desde SQL:", datos)
        for p in datos:
            self.tabla_est.insert("", "end", values=(f"{p[1]} {p[2]}", p[0], p[4], p[9], p[10]))

    def seleccionar_estudiante(self, event):
        seleccion = self.tabla_est.selection()
        if not seleccion:
            return
        valores = self.tabla_est.item(seleccion[0], "values")
        cedula = valores[1]
        p = PersonaDAO.buscar_persona(cedula)
        if not p:
            return

        self.limpiar_estudiante()
        self.txt_cedu_estu.insert(0, p.IdPersona)
        self.txt_nom_estu.insert(0, p.Nombre)
        self.txt_apelli_estu.insert(0, p.Apellidos)
        self.txt_nacio_estu.insert(0, p.Nacionalidad)
        self.cmb_carrera_estu.set(p.Carrera)
        self.cmb_estadoCivil_est.set(p.EstadoCivil)
        self.txt_anio_estu.insert(0, str(p.FechaIngreso)[:4])
        self.txt_fecha_nac_estu.insert(0, str(p.FechaNacimiento))
        self.txt_tel_estu.insert(0, p.Telefono)
        self.txt_correo_estu.insert(0, p.Correo)

    def modificar_estudiante(self):
        cedula = self.txt_cedu_estu.get().strip()
        if not cedula:
            messagebox.showwarning("Atencion", "Seleccione un estudiante de la tabla", parent=self.ventana)
            return

        try:
            datetime.strptime(self.txt_fecha_nac_estu.get().strip(), "%Y-%m-%d")
        except ValueError:
            messagebox.showerror("Error", "La fecha de nacimiento debe tener formato AAAA-MM-DD.", parent=self.ventana)
            return

        anio = self.txt_anio_estu.get().strip()
        fecha_ingreso = f"{anio}-01-01" if len(anio) == 4 and anio.isdigit() else anio

        ok = PersonaDAO.actualizar_persona(
            cedula,
            self.txt_nom_estu.get().strip(),
            self.txt_apelli_estu.get().strip(),
            self.txt_nacio_estu.get().strip(),
            self.cmb_carrera_estu.get().strip(),
            self.cmb_estadoCivil_est.get().strip(),
            fecha_ingreso,
            self.txt_fecha_nac_estu.get().strip(),
            self.txt_tel_estu.get().strip(),
            self.txt_correo_estu.get().strip(),
            "Estudiante"
        )
        if ok:
            messagebox.showinfo("Listo", "Estudiante modificado correctamente", parent=self.ventana)
            self.limpiar_estudiante()
            self.cargar_estudiantes()
        else:
            messagebox.showerror("Error", "No se pudo modificar el estudiante", parent=self.ventana)

    def eliminar_estudiante(self):
        cedula = self.txt_cedu_estu.get().strip()
        if not cedula:
            messagebox.showwarning("Atencion", "Seleccione un estudiante de la tabla", parent=self.ventana)
            return

        if not messagebox.askyesno("Confirmar", f"¿Eliminar al estudiante con cédula {cedula}?", parent=self.ventana):
            return

        if PersonaDAO.eliminar_persona(cedula):
            messagebox.showinfo("Listo", "Estudiante eliminado correctamente", parent=self.ventana)
            self.limpiar_estudiante()
            self.cargar_estudiantes()
        else:
            messagebox.showerror("Error", "No se pudo eliminar (verifique si tiene préstamos asociados)", parent=self.ventana)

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
#Ventana LIBRO GUI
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
        
        # --- FILA 4: Publico Meta ---
        tk.Label(frame_form, text="Publico Meta:").grid(row=3, column=2, sticky="w", padx=(15, 0), pady=5)
        self.cmb_publico_lib = ttk.Combobox(
            frame_form,
            values=["General", "Infantil", "Juvenil", "Adulto", "Academico"],
            state="readonly",
            width=19
        )
        self.cmb_publico_lib.set("General")
        self.cmb_publico_lib.grid(row=3, column=3, padx=10, pady=5)
        
        #--- FILA 5: Cantidad ---
        tk.Label(frame_form, text="Cantidad Disponible:").grid(row=4, column=0, sticky="w", pady=5)
        self.txt_cant_lib = tk.Entry(frame_form, width=22)
        self.txt_cant_lib.insert(0, "1")
        self.txt_cant_lib.grid(row=4, column=1, padx=10, pady=5)
         
        # --- Botones ---
        frame_botones = tk.Frame(self.tab_libro)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Guardar", width=12, command=self.guardar_libro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Modificar", width=12, command=self.modificar_libro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Eliminar", width=12, command=self.eliminar_libro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_libro).pack(side="left", padx=5)

        # --- Tabla Libros ---
        columnas = ("nombre", "codigo", "autor", "estado", "prestamos")
        self.tabla_lib = ttk.Treeview(self.tab_libro, columns=columnas, show="headings")
        self.tabla_lib.heading("nombre", text="Nombre de Libro")
        self.tabla_lib.heading("codigo", text="Codigo")
        self.tabla_lib.heading("autor", text="Autor")
        self.tabla_lib.heading("estado", text="Estado")
        self.tabla_lib.pack(fill="both", expand=True, padx=15, pady=10)
        self.tabla_lib.bind("<<TreeviewSelect>>", self.seleccionar_libro)
        self.cargar_libros()

    def limpiar_libro(self):
        self.txt_nom_lib.delete(0, tk.END)
        self.txt_cod_lib.delete(0, tk.END)
        self.txt_isbn_lib.delete(0, tk.END)
        self.txt_autor_lib.delete(0, tk.END)
        self.txt_edicion_lib.delete(0, tk.END)
        self.txt_anio_lib.delete(0, tk.END)
        self.cmb_estado_lib.set("Selecionar")

    #====================================================================================================
    #Ventana pestaña de inactivar
    #====================================================================================================
    
    def armar_tab_inactivar(self):

        #GUI VISUAL VENTANA
        frame_form = tk.LabelFrame(self.tab_inactivar, text="Buscar e Inactivar / Restaurar Libro", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_form, text="Filtrar por:").grid(row=0, column=0, sticky="w", pady=5)
        self.cmb_filtro_inac = ttk.Combobox(
            frame_form,
            values=["Nombre", "Codigo", "ISBN", "Autor"],
            state="readonly",
            width=14
        )
        self.cmb_filtro_inac.set("Nombre")
        self.cmb_filtro_inac.grid(row=0, column=1, padx=5, pady=5)

        self.txt_filtro_inac = tk.Entry(frame_form, width=25)
        self.txt_filtro_inac.grid(row=0, column=2, padx=5, pady=5)
        tk.Button(frame_form, text="Buscar", width=10, command=self.buscar_para_inactivar).grid(row=0, column=3, padx=5)
        tk.Button(frame_form, text="Ver Todos", width=10, command=self.cargar_inactivos).grid(row=0, column=4, padx=5)

        tk.Label(frame_form, text="Codigo del libro:").grid(row=1, column=0, sticky="w", pady=5)
        self.txt_dev_lib = tk.Entry(frame_form, width=22)
        self.txt_dev_lib.grid(row=1, column=1, columnspan=2, sticky="w", padx=5, pady=5)

        #BOTONES
        frame_botones = tk.Frame(self.tab_inactivar)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Inactivar", width=12, command=self.inactivar_libro).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Restaurar", width=12, command=self.restaurar_libro).pack(side="left", padx=5)

        #GUI TABLA
        columnas = ("codigo", "nombre", "isbn", "autor", "estado")
        self.tabla_inac = ttk.Treeview(self.tab_inactivar, columns=columnas, show="headings")
        self.tabla_inac.heading("codigo", text="Código")
        self.tabla_inac.heading("nombre", text="Nombre")
        self.tabla_inac.heading("isbn", text="ISBN")
        self.tabla_inac.heading("autor", text="Autor")
        self.tabla_inac.heading("estado", text="Estado")
        self.tabla_inac.pack(fill="both", expand=True, padx=15, pady=10)
        self.tabla_inac.bind("<<TreeviewSelect>>", self.seleccionar_para_inactivar)

        self.cargar_inactivos()
        
    def guardar_libro(self):
        codigo = self.txt_cod_lib.get().strip()
        nombre = self.txt_nom_lib.get().strip()
        if not nombre or not codigo:
            messagebox.showwarning("Atencion", "Complete el nombre y codigo del libro", parent=self.ventana)
            return

        try:
            cantidad = int(self.txt_cant_lib.get().strip())
            if cantidad < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "La cantidad disponible debe ser un numero entero >= 0.", parent=self.ventana)
            return

        ok = LibroDAO.insertar_libro(
            codigo,
            nombre,
            self.txt_isbn_lib.get().strip(),
            self.txt_autor_lib.get().strip(),
            self.txt_edicion_lib.get().strip(),
            self.txt_anio_lib.get().strip(),
            "Disponible",
            self.cmb_condicion_lib.get(),
            self.cmb_publico_lib.get(),
            cantidad
        )
        if ok is True:
            messagebox.showinfo("Listo", "Libro guardado.", parent=self.ventana)
            self.limpiar_libro()
            self.cargar_libros()
            self.cargar_inactivos()
        else:
            messagebox.showerror("Error", str(ok), parent=self.ventana)

    def seleccionar_para_inactivar(self, event):
        sel = self.tabla_inac.selection()
        if not sel:
            return
        codigo = self.tabla_inac.item(sel[0], "values")[0]
        self.txt_dev_lib.delete(0, tk.END)
        self.txt_dev_lib.insert(0, codigo)

    def buscar_para_inactivar(self):
        criterio = self.cmb_filtro_inac.get()
        texto = self.txt_filtro_inac.get().strip()
        self.tabla_inac.delete(*self.tabla_inac.get_children())
        for l in LibroDAO.filtrar_libros(criterio, texto):
            self.tabla_inac.insert("", "end", values=(l.CodigoLibro, l.Nombre, l.ISBN, l.Autor, l.Estado))

    def cargar_inactivos(self):
        self.tabla_inac.delete(*self.tabla_inac.get_children())
        for l in LibroDAO.consultar_libros():
            self.tabla_inac.insert("", "end", values=(l.CodigoLibro, l.Nombre, l.ISBN, l.Autor, l.Estado))

    def limpiar_inactivar(self):
        self.txt_dev_lib.delete(0, tk.END)

    def seleccionar_libro(self, event):
        seleccion = self.tabla_lib.selection()
        if not seleccion:
            return
        valores = self.tabla_lib.item(seleccion[0], "values")
        codigo = valores[1]
        l = LibroDAO.buscar_libro(codigo)
        if not l:
            return

        self.limpiar_libro()
        self.txt_cod_lib.insert(0, l.CodigoLibro)
        self.txt_nom_lib.insert(0, l.Nombre)
        self.txt_isbn_lib.insert(0, l.ISBN)
        self.txt_autor_lib.insert(0, l.Autor)
        self.txt_edicion_lib.insert(0, l.Edicion)
        self.txt_anio_lib.insert(0, l.Publicacion)
        self.cmb_condicion_lib.set(l.Condicion)
        self.cmb_publico_lib.set(l.PublicoMeta)
        self.txt_cant_lib.delete(0, tk.END)
        self.txt_cant_lib.insert(0, str(l.CantidadDisponible))

    def modificar_libro(self):
        codigo = self.txt_cod_lib.get().strip()
        if not codigo:
            messagebox.showwarning("Atencion", "Seleccione un libro de la tabla", parent=self.ventana)
            return

        libro_actual = LibroDAO.buscar_libro(codigo)
        if not libro_actual:
            messagebox.showerror("Error", "No se encontró el libro en la base de datos", parent=self.ventana)
            return

        try:
            cantidad = int(self.txt_cant_lib.get().strip())
            if cantidad < 0:
                raise ValueError
        except ValueError:
            messagebox.showerror("Error", "La cantidad disponible debe ser un numero entero >= 0.", parent=self.ventana)
            return

        ok = LibroDAO.actualizar_libro(
            codigo,
            self.txt_nom_lib.get().strip(),
            self.txt_isbn_lib.get().strip(),
            self.txt_autor_lib.get().strip(),
            self.txt_edicion_lib.get().strip(),
            self.txt_anio_lib.get().strip(),
            libro_actual.Estado,
            self.cmb_condicion_lib.get(),
            self.cmb_publico_lib.get(),
            cantidad
        )
        if ok:
            messagebox.showinfo("Listo", "Libro modificado correctamente.", parent=self.ventana)
            self.limpiar_libro()
            self.cargar_libros()
            self.cargar_inactivos()
        else:
            messagebox.showerror("Error", "No se pudo modificar el libro.", parent=self.ventana)

    def eliminar_libro(self):
        codigo = self.txt_cod_lib.get().strip()
        if not codigo:
            messagebox.showwarning("Atencion", "Seleccione un libro de la tabla", parent=self.ventana)
            return

        if not messagebox.askyesno("Confirmar", f"¿Eliminar el libro {codigo}?", parent=self.ventana):
            return

        if LibroDAO.eliminar_libro(codigo):
            messagebox.showinfo("Listo", "Libro eliminado correctamente.", parent=self.ventana)
            self.limpiar_libro()
            self.cargar_libros()
            self.cargar_inactivos()
        else:
            messagebox.showerror("Error", "No se pudo eliminar (verifique si tiene préstamos asociados).", parent=self.ventana)           
            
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
        self.cmb_publico_lib.set("General")
        self.txt_cant_lib.delete(0, tk.END)
        self.txt_cant_lib.insert(0, "1")
        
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

            if str(l.Estado).lower() == "inactivo":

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

        print("VALOR DE OK:", ok) #Prueba de validación en Consola.

        if ok is True:
            messagebox.showinfo(
                "Listo", f"Prestamo registrado hasta {fecha_devolucion}", 
                parent=self.ventana
            )
            
            self.limpiar_prestamo()
            self.cargar_prestamos()
            self.cargar_devoluciones()

        else:

            messagebox.showerror(
                "Error",
                str(ok),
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
        tk.Button(frame_botones, text="Pagar Multa", width=12, command=self.pagar_multa).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar_devolucion).pack(side="left", padx=5)

        columnas = ("ID", "Cedula persona", "Codigo libro", "Fecha Devolucion", "Multa", "Estado Multa")
        self.tabla_devolucion = ttk.Treeview(self.tab_devolucion, columns=columnas, show="headings")
        self.tabla_devolucion.heading("ID", text="ID")
        self.tabla_devolucion.heading("Cedula persona", text="Cedula persona")
        self.tabla_devolucion.heading("Codigo libro", text="Codigo libro")
        self.tabla_devolucion.heading("Fecha Devolucion", text="Fecha Devolucion")
        self.tabla_devolucion.heading("Multa", text="Multa")
        self.tabla_devolucion.heading("Estado Multa", text="Estado Multa")
        self.tabla_devolucion.column("ID", width=50, anchor="center")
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
                if p.Multa and p.Multa > 0:
                    estado_multa = "Pagada" if p.MultaPagada else "Pendiente"
                else:
                    estado_multa = "Sin multa"

                self.tabla_devolucion.insert(
                    "",
                    "end",
                    values=(p.IdPrestamo, p.IdPersona, p.CodigoLibro, p.FechaRealDevolucion, f"₡{p.Multa}", estado_multa)
                )

    def pagar_multa(self):
        seleccion = self.tabla_devolucion.selection()
        if not seleccion:
            messagebox.showwarning("Atencion", "Seleccione una devolución de la tabla.", parent=self.ventana)
            return

        valores = self.tabla_devolucion.item(seleccion[0], "values")
        id_prestamo = valores[0]
        monto = valores[4]
        estado_multa = valores[5]

        if estado_multa != "Pendiente":
            messagebox.showinfo("Informacion", "Este préstamo no tiene una multa pendiente.", parent=self.ventana)
            return

        #Verificación de pago de la multa.
        if not messagebox.askyesno(
            "Confirmar pago",
            f"¿Registrar el pago de la multa de {monto} del préstamo #{id_prestamo}?",
            parent=self.ventana
        ):
            return

        resultado = PrestamoDAO.pagar_multa(id_prestamo)
        if resultado is True:
            messagebox.showinfo("Listo", "Multa pagada. La persona ya puede solicitar nuevos préstamos.", parent=self.ventana)
            self.cargar_devoluciones()
        else:
            messagebox.showerror("Error", str(resultado), parent=self.ventana)

    def limpiar_devolucion(self):
        self.txt_ced_dev.delete(0, tk.END)
        self.txt_lib_dev.delete(0, tk.END)

#Ventana Funcionarios
class VentanaFuncionarios:
    def __init__(self, ventana_padre):
        self.ventana = tk.Toplevel(ventana_padre)
        self.ventana.title("Mantenimiento de Funcionarios")
        self.ventana.geometry("850x550")

        frame_form = tk.LabelFrame(self.ventana, text="Datos del Funcionario", padx=10, pady=10)
        frame_form.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_form, text="Identificacion:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_id = tk.Entry(frame_form, width=22)
        self.txt_id.grid(row=0, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Nombre:").grid(row=0, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_nombre = tk.Entry(frame_form, width=25)
        self.txt_nombre.grid(row=0, column=3, padx=10, pady=5)

        tk.Label(frame_form, text="Usuario:").grid(row=1, column=0, sticky="w", pady=5)
        self.txt_usuario = tk.Entry(frame_form, width=22)
        self.txt_usuario.grid(row=1, column=1, padx=10, pady=5)

        tk.Label(frame_form, text="Contrasena:").grid(row=1, column=2, sticky="w", padx=(15, 0), pady=5)
        self.txt_contra = tk.Entry(frame_form, width=25, show="*")
        self.txt_contra.grid(row=1, column=3, padx=10, pady=5)

        tk.Label(frame_form, text="Estado:").grid(row=2, column=0, sticky="w", pady=5)
        self.cmb_estado = ttk.Combobox(frame_form, values=["Activo", "Inactivo"], state="readonly", width=19)
        self.cmb_estado.set("Activo")
        self.cmb_estado.grid(row=2, column=1, padx=10, pady=5)

        frame_botones = tk.Frame(self.ventana)
        frame_botones.pack(pady=5)
        tk.Button(frame_botones, text="Guardar", width=12, command=self.guardar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Modificar", width=12, command=self.modificar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Eliminar", width=12, command=self.eliminar).pack(side="left", padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar).pack(side="left", padx=5)

        columnas = ("id", "nombre", "usuario", "estado")
        self.tabla = ttk.Treeview(self.ventana, columns=columnas, show="headings")
        self.tabla.heading("id", text="Identificacion")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("usuario", text="Usuario")
        self.tabla.heading("estado", text="Estado")
        self.tabla.pack(fill="both", expand=True, padx=15, pady=10)
        self.tabla.bind("<<TreeviewSelect>>", self.seleccionar)

        self.cargar()

    def cargar(self):
        self.tabla.delete(*self.tabla.get_children())
        for f in FuncionarioDAO.consultar_funcionarios():
            self.tabla.insert("", "end", values=(f.IdFuncionario, f.Nombre, f.Usuario, f.Estado))

    def limpiar(self):
        self.txt_id.delete(0, tk.END)
        self.txt_nombre.delete(0, tk.END)
        self.txt_usuario.delete(0, tk.END)
        self.txt_contra.delete(0, tk.END)
        self.cmb_estado.set("Activo")

    def seleccionar(self, event):
        sel = self.tabla.selection()
        if not sel:
            return
        id_func = self.tabla.item(sel[0], "values")[0]
        f = FuncionarioDAO.buscar_funcionario(id_func)
        if not f:
            return
        self.limpiar()
        self.txt_id.insert(0, f.IdFuncionario)
        self.txt_nombre.insert(0, f.Nombre)
        self.txt_usuario.insert(0, f.Usuario)
        self.txt_contra.insert(0, f.Contrasena)
        self.cmb_estado.set(f.Estado)

    def guardar(self):
        id_f = self.txt_id.get().strip()
        nom = self.txt_nombre.get().strip()
        usu = self.txt_usuario.get().strip()
        con = self.txt_contra.get().strip()
        est = self.cmb_estado.get()
        if not id_f or not nom or not usu or not con:
            messagebox.showwarning("Atencion", "Complete todos los campos.", parent=self.ventana)
            return
        if FuncionarioDAO.insertar_funcionario(id_f, nom, usu, con, est):
            messagebox.showinfo("Exito", "Funcionario guardado.", parent=self.ventana)
            self.limpiar()
            self.cargar()
        else:
            messagebox.showerror("Error", "No se pudo guardar (verifique ID o usuario duplicado).", parent=self.ventana)

    def modificar(self):
        id_f = self.txt_id.get().strip()
        if not id_f:
            messagebox.showwarning("Atencion", "Seleccione un funcionario de la tabla.", parent=self.ventana)
            return
        if FuncionarioDAO.actualizar_funcionario(
            id_f,
            self.txt_nombre.get().strip(),
            self.txt_usuario.get().strip(),
            self.txt_contra.get().strip(),
            self.cmb_estado.get()
        ):
            messagebox.showinfo("Exito", "Funcionario modificado.", parent=self.ventana)
            self.limpiar()
            self.cargar()
        else:
            messagebox.showerror("Error", "No se pudo modificar el funcionario.", parent=self.ventana)

    def eliminar(self):
        id_f = self.txt_id.get().strip()
        if not id_f:
            messagebox.showwarning("Atencion", "Seleccione un funcionario de la tabla.", parent=self.ventana)
            return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar al funcionario {id_f}?", parent=self.ventana):
            return
        if FuncionarioDAO.eliminar_funcionario(id_f):
            messagebox.showinfo("Exito", "Funcionario eliminado.", parent=self.ventana)
            self.limpiar()
            self.cargar()
        else:
            messagebox.showerror("Error", "No se pudo eliminar el funcionario.", parent=self.ventana)

#Agregué una pantalla de consulta de libros pendientes de devolución.
class VentanaPendientes:
    def __init__(self, ventana_padre):
        self.ventana = tk.Toplevel(ventana_padre)
        self.ventana.title("Consulta de Libros Pendientes de Devolucion")
        self.ventana.geometry("1100x550")

        frame_filtro = tk.LabelFrame(
            self.ventana,
            text="Fecha de referencia para calcular retraso (AAAA-MM-DD)",
            padx=10,
            pady=10
        )
        frame_filtro.pack(fill="x", padx=15, pady=10)

        tk.Label(frame_filtro, text="Fecha de consulta:").pack(side="left", padx=5)
        self.txt_fecha = tk.Entry(frame_filtro, width=15)
        self.txt_fecha.insert(0, date.today().strftime("%Y-%m-%d"))
        self.txt_fecha.pack(side="left", padx=5)

        tk.Button(frame_filtro, text="Consultar", width=12, command=self.cargar_pendientes).pack(side="left", padx=5)
        tk.Button(frame_filtro, text="Hoy", width=10, command=self.restablecer_hoy).pack(side="left", padx=5)

        columnas = (
            "codigo", "isbn", "titulo", "identificacion",
            "tipo", "nombre", "fecha_devolucion", "dias_retraso"
        )
        self.tabla = ttk.Treeview(self.ventana, columns=columnas, show="headings")
        self.tabla.heading("codigo", text="Codigo Libro")
        self.tabla.heading("isbn", text="ISBN")
        self.tabla.heading("titulo", text="Titulo")
        self.tabla.heading("identificacion", text="Identificacion")
        self.tabla.heading("tipo", text="Tipo Persona")
        self.tabla.heading("nombre", text="Nombre")
        self.tabla.heading("fecha_devolucion", text="Fecha Devolucion")
        self.tabla.heading("dias_retraso", text="Dias Retraso")

        self.tabla.column("codigo", width=90, anchor="center")
        self.tabla.column("isbn", width=110, anchor="center")
        self.tabla.column("titulo", width=200)
        self.tabla.column("identificacion", width=110, anchor="center")
        self.tabla.column("tipo", width=95, anchor="center")
        self.tabla.column("nombre", width=180)
        self.tabla.column("fecha_devolucion", width=115, anchor="center")
        self.tabla.column("dias_retraso", width=95, anchor="center")

        self.tabla.pack(fill="both", expand=True, padx=15, pady=10)

        self.cargar_pendientes()

    def restablecer_hoy(self):
        self.txt_fecha.delete(0, tk.END)
        self.txt_fecha.insert(0, date.today().strftime("%Y-%m-%d"))
        self.cargar_pendientes()

    def cargar_pendientes(self):
        fecha_texto = self.txt_fecha.get().strip()
        try:
            fecha_consulta = datetime.strptime(fecha_texto, "%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror("Error", "La fecha debe tener formato AAAA-MM-DD.", parent=self.ventana)
            return

        if fecha_consulta < date.today():
            messagebox.showerror(
                "Error",
                "La fecha de consulta no puede ser menor a la fecha actual.",
                parent=self.ventana
            )
            return

        self.tabla.delete(*self.tabla.get_children())
        for fila in PrestamoDAO.consultar_libros_pendientes():
            fecha_dev = fila.FechaDevolucion
            dias_retraso = max(0, (fecha_consulta - fecha_dev).days)
            self.tabla.insert(
                "",
                "end",
                values=(
                    fila.CodigoLibro,
                    fila.ISBN,
                    fila.Titulo,
                    fila.IdPersona,
                    fila.TipoPersona,
                    fila.NombrePersona,
                    str(fecha_dev),
                    dias_retraso
                )
            )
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
        text="Desarrollado por: ",
        font=("Arial", 14, "bold")
    ).pack()

    tk.Label(
        ventana,
        text="Emerson Noel Hernandez Manzanares",
        font=("Arial", 14 , "bold")
    ).pack(pady=5)

    tk.Label(
        ventana,
        text="Oliver Sebastián Naranjo Ramírez",
        font=("Arial", 14 , "bold")
    ).pack(pady=5)

    tk.Button(
        ventana,
        text="Cerrar",
        width=14,
        command=ventana.destroy
    ).pack(pady=15)


def iniciar_menu_principal():
    root = tk.Tk()
    root.title("Menu Principal - Biblioteca")
    root.geometry("500x540")

    tk.Label(root, text="Sistema de Biblioteca", font=("Arial", 14, "bold")).pack(pady=(20, 15))

    tk.Button(root, text="REGISTRO DE DOCENTES Y ESTUDIANTES", width=35, height=2, command=lambda: VentanaPersonas(root)).pack(pady=8)
    tk.Button(root, text="REGISTRO DE LIBROS", width=35, height=2, command=lambda: VentanaLibro(root)).pack(pady=8)
    tk.Button(root, text="REGISTRO DE PRESTAMOS", width=35, height=2, command=lambda: VentanaPrestamo(root)).pack(pady=8)
    tk.Button(root, text="LIBROS PENDIENTES DE DEVOLUCION", width=35, height=2, command=lambda: VentanaPendientes(root)).pack(pady=8)
    tk.Button(root, text="MANTENIMIENTO DE FUNCIONARIOS", width=35, height=2, command=lambda: VentanaFuncionarios(root)).pack(pady=8)
    tk.Button(root, text="ACERCA DE", width=35, height=2, command=lambda: ventana_acerca_de(root)).pack(pady=8)

    root.mainloop()


def iniciar_aplicacion():
    login = tk.Tk()
    login.title("Inicio de Sesion - Biblioteca")
    login.geometry("360x230")
    login.resizable(False, False)

    tk.Label(login, text="Acceso de Funcionarios", font=("Arial", 13, "bold")).pack(pady=(15, 10))

    frame = tk.Frame(login, padx=20)
    frame.pack(fill="x")

    tk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky="w", pady=6)
    txt_usuario = tk.Entry(frame, width=22)
    txt_usuario.grid(row=0, column=1, padx=8, pady=6)

    tk.Label(frame, text="Contrasena:").grid(row=1, column=0, sticky="w", pady=6)
    txt_contra = tk.Entry(frame, width=22, show="*")
    txt_contra.grid(row=1, column=1, padx=8, pady=6)

    def ingresar():
        usu = txt_usuario.get().strip()
        con = txt_contra.get().strip()
        if not usu or not con:
            messagebox.showwarning("Atencion", "Ingrese usuario y contraseña.", parent=login)
            return

        valido, resultado = FuncionarioDAO.validar_credenciales(usu, con)
        if valido:
            login.destroy()
            iniciar_menu_principal()
        else:
            messagebox.showerror("Acceso denegado", str(resultado), parent=login)

    tk.Button(login, text="Ingresar", width=15, command=ingresar).pack(pady=15)
    login.bind("<Return>", lambda e: ingresar())
    login.mainloop()


# Prueba rapida individual
if __name__ == "__main__":
    iniciar_aplicacion()