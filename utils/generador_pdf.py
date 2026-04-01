from fpdf import FPDF
import os

class Documentos:
    @staticmethod
    def generar_pdf_adopcion(nombre_mascota, nombre_adoptante, telefono):
        if not os.path.exists("documentos"):
            os.makedirs("documentos")

        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        # Título
        pdf.set_font("Arial", style="B", size=16)
        pdf.cell(200, 10, txt="Formulario de Adopción - AdoptaMX", ln=True, align='C')
        pdf.ln(10)

        # Datos
        pdf.set_font("Arial", size=12)
        pdf.cell(200, 10, txt=f"Mascota seleccionada: {nombre_mascota}", ln=True)
        pdf.cell(200, 10, txt=f"Nombre del solicitante: {nombre_adoptante}", ln=True)
        pdf.cell(200, 10, txt=f"Teléfono de contacto: {telefono}", ln=True)
        pdf.ln(20) # Espacio grande

        pdf.cell(200, 10, txt="Firma de compromiso: _____________________", ln=True)
        pdf.cell(200, 10, txt="Al firmar, acepto los términos y condiciones del refugio.", ln=True)

        nombre_archivo = f"documentos/solicitud_{nombre_mascota.replace(' ', '_')}.pdf"
        pdf.output(nombre_archivo)
        print(f"✅ PDF generado exitosamente: {nombre_archivo}")

        return nombre_archivo