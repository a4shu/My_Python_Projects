import tkinter as tk  # Tkinter library ko import kiya, jisse GUI window aur buttons bana sakte hain
from tkinter import filedialog, messagebox  # filedialog files select/save karne aur messagebox messages dikhane ke kaam aata hai
from pypdf import PdfWriter  # PdfWriter class PDF files ko merge aur write karne ke kaam aati hai
import os  # os library file aur folder se jude operations karne ke kaam aati hai

def select_pdfs():  # PDF files select karne ke liye function banaya
    files = filedialog.askopenfilenames(  # Computer se multiple files select karne ki window kholta hai
        title="Select PDF files to merge",  # File selection window ka title set karta hai
        filetypes=[("PDF files", "*.pdf")]  # Sirf PDF files dikhata hai
    )
    if files:  # Check karta hai ki user ne koi file select ki hai ya nahi
        pdf_list.delete(0, tk.END)  # Listbox mein pehle se maujood sabhi files hata deta hai
        for file in files:  # Selected files par ek-ek karke loop chalata hai
            pdf_list.insert(tk.END, file)  # Har selected PDF ka path Listbox mein add karta hai

def merge_pdfs():  # Selected PDF files ko merge karne ke liye function banaya
    pdfs = list(pdf_list.get(0, tk.END))  # Listbox se sabhi PDF paths lekar unki list banata hai
    if not pdfs:  # Check karta hai ki PDF list khaali hai ya nahi
        messagebox.showerror("Error", "No PDF files selected!")  # Koi PDF select na hone par error message dikhata hai
        return  # Function ko yahin rok deta hai

    merger = PdfWriter()  # PDF files ko merge karne ke liye PdfWriter object banata hai
    try:  # Is block mein PDF merge karne ka code hai, jisme errors handle kiye jayenge
        for pdf in pdfs:  # Selected PDF files par ek-ek karke loop chalata hai
            merger.append(pdf)  # Current PDF ko merger mein add karta hai

        output_file = filedialog.asksaveasfilename(  # Merged PDF save karne ke liye location aur filename poochta hai
            defaultextension=".pdf",  # File ka default extension PDF rakhta hai
            filetypes=[("PDF files", "*.pdf")],  # Save window mein PDF file type dikhata hai
            title="Save merged PDF as"  # Save window ka title set karta hai
        )
        if output_file:  # Check karta hai ki user ne save location select ki hai ya nahi
            merger.write(output_file)  # Merged PDF ko selected location par save karta hai
            merger.close()  # PDF writer ko close karta hai aur resources release karta hai
            messagebox.showinfo(  # Successful merging ka message dikhata hai
                "Success",
                f"PDFs merged successfully into {os.path.basename(output_file)}"  # Saved PDF ka filename message mein dikhata hai
            )
    except Exception as e:  # PDF merge karte waqt aane wale errors ko pakadta hai
        messagebox.showerror("Error", f"An error occurred: {str(e)}")  # Error ka reason messagebox mein dikhata hai

root = tk.Tk()  # Main application window banata hai
root.title("PDF Merger")  # Application window ka title set karta hai
root.geometry("400x300")  # Window ki width 400 aur height 300 pixels rakhta hai

select_button = tk.Button(root, text="Select PDF Files", command=select_pdfs)  # PDF select karne ka button banata hai jo select_pdfs function chalata hai
select_button.pack(pady=10)  # Button ko window mein place karta hai aur vertical spacing deta hai

pdf_list = tk.Listbox(root, selectmode=tk.MULTIPLE, width=50, height=10)  # Selected PDFs dikhane ke liye multiple-selection Listbox banata hai
pdf_list.pack(pady=10)  # Listbox ko window mein place karta hai

merge_button = tk.Button(root, text="Merge PDFs", command=merge_pdfs)  # PDFs merge karne ka button banata hai jo merge_pdfs function chalata hai
merge_button.pack(pady=10)  # Merge button ko window mein place karta hai

root.mainloop()  # GUI application ko continuously chalata hai aur user ke actions ka wait karta hai