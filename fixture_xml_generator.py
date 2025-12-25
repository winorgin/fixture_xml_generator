import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import xml.etree.ElementTree as ET
import os
import datetime
MATERIAL_MAP = {
    "氧化锆": "Zirk",
    "树脂": "Pmma",
    "Peek": "Peek",
    "钛合金": "Ti",
    "铝": "Ti",
    "钴铬": "Cocr",
}

class App:
    def __init__(self, root):
        self.root = root
        root.title("夹具 XML 生成器")

        frm = ttk.Frame(root, padding=12)
        frm.grid(row=0, column=0, sticky=("n","s","e","w"))

        # Inputs
        self.entries = {}
        fields = [
            ("夹具编码", "code"),
            ("夹具编号", "number"),
            ("厚度 (整数或小数)", "thickness"),
            ("颜色", "color"),
        ]
        for i, (label, key) in enumerate(fields):
            ttk.Label(frm, text=label).grid(row=i, column=0, sticky="w", pady=4)
            ent = ttk.Entry(frm, width=30)
            ent.grid(row=i, column=1, sticky="w", pady=4)
            self.entries[key] = ent

        ttk.Label(frm, text="材料").grid(row=4, column=0, sticky="w", pady=4)
        self.material_var = tk.StringVar()
        materials = ["氧化锆", "树脂", "Peek", "钛合金", "铝", "钴铬"]
        self.material_cb = ttk.Combobox(frm, values=materials, state="readonly", textvariable=self.material_var)
        self.material_cb.grid(row=4, column=1, sticky="w", pady=4)
        self.material_cb.current(0)

        ttk.Label(frm, text="收缩率 (ExpansionFactor 1.0 - 1.3)").grid(row=5, column=0, sticky="w", pady=4)
        self.shrink_ent = ttk.Entry(frm, width=30)
        self.shrink_ent.grid(row=5, column=1, sticky="w", pady=4)
        self.shrink_ent.insert(0, "1.25")

        btn_frame = ttk.Frame(frm)
        btn_frame.grid(row=6, column=0, columnspan=2, pady=(10,0))
        gen_btn = ttk.Button(btn_frame, text="生成 XML", command=self.generate_xml)
        gen_btn.grid(row=0, column=0, padx=6)
        save_btn = ttk.Button(btn_frame, text="选择输出目录并生成", command=self.generate_xml_save)
        save_btn.grid(row=0, column=1, padx=6)

    def validate(self, code, number, thickness, color, material, expansion):
        if not code or not number:
            raise ValueError("夹具编码和夹具编号为必填项。")
        try:
            exp = float(expansion)
        except Exception:
            raise ValueError("收缩率必须是数字，例如 1.25。")
        if exp < 1.0 or exp > 1.3:
            raise ValueError("ExpansionFactor 的取值范围为 1.0 到 1.3。")
        # 特别提示：锆块限制为 1~1.3（与上面一致）
        if material == "氧化锆":
            if exp < 1.0 or exp > 1.3:
                raise ValueError("锆块收缩率限制为 1 到 1.3。")
        return exp

    def build_tree(self, expansion, comment, name):
        root = ET.Element('Root', version="2")
        blankRefs = ET.SubElement(root, 'BlankReferences')
        blankRef = ET.SubElement(blankRefs, 'BlankReference')
        exp_el = ET.SubElement(blankRef, 'ExpansionFactor')
        exp_el.text = str(expansion)
        ET.SubElement(blankRef, 'Retract')
        comment_el = ET.SubElement(blankRef, 'Comment')
        comment_el.text = comment
        blankDef = ET.SubElement(blankRef, 'BlankDefinition')
        name_el = ET.SubElement(blankDef, 'Name')
        name_el.text = name
        material_el = ET.SubElement(blankDef, 'material')
        material_el.text = '1'
        return ET.ElementTree(root)

    def generate_xml(self):
        code = self.entries['code'].get().strip()
        number = self.entries['number'].get().strip()
        thickness = self.entries['thickness'].get().strip()
        color = self.entries['color'].get().strip()
        material = self.material_var.get()
        expansion = self.shrink_ent.get().strip()
        try:
            exp = self.validate(code, number, thickness, color, material, expansion)
        except ValueError as e:
            messagebox.showerror("输入错误", str(e))
            return

        mat_code = MATERIAL_MAP.get(material, material)
        name = f"{mat_code}{thickness}-{color}"
        comment = f"{code}-{number}"

        tree = self.build_tree(exp, comment, name)
        # 默认输出到当前目录，文件名由编码-编号命名
        fname = f"{code}-{number}.xml"
        outpath = os.path.join(os.getcwd(), fname)
        tree.write(outpath, encoding='utf-8', xml_declaration=True)
        messagebox.showinfo("成功", f"已生成 XML:\n{outpath}")

    def generate_xml_save(self):
        code = self.entries['code'].get().strip()
        number = self.entries['number'].get().strip()
        thickness = self.entries['thickness'].get().strip()
        color = self.entries['color'].get().strip()
        material = self.material_var.get()
        expansion = self.shrink_ent.get().strip()
        try:
            exp = self.validate(code, number, thickness, color, material, expansion)
        except ValueError as e:
            messagebox.showerror("输入错误", str(e))
            return

        mat_code = MATERIAL_MAP.get(material, material)
        name = f"{mat_code}{thickness}-{color}"
        comment = f"{code}-{number}"
        xml_time = datetime.datetime.now().strftime("%Y%m%d")
        tree = self.build_tree(exp, comment, name)
        default_name = f"{xml_time}-{code}-{number}.xml"
        fpath = filedialog.asksaveasfilename(defaultextension='.xml', initialfile=default_name,
                                             filetypes=[('XML files','*.xml'),('All files','*.*')])
        if not fpath:
            return
        tree.write(fpath, encoding='utf-8', xml_declaration=True)
        messagebox.showinfo("成功", f"已生成 XML:\n{fpath}")

if __name__ == '__main__':
    root = tk.Tk()
    app = App(root)
    root.mainloop()
