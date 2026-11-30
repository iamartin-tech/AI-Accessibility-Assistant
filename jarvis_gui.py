"""Optional Tkinter interface for the JARVIS Document Assistant."""
import sys
import os
import subprocess
import platform
import shutil
import threading
import queue
from pathlib import Path
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, simpledialog
import aiproject as core

BG, PANEL, FG, ACCENT = '#101827', '#202d40', '#e5edf8', '#60a5fa'


class JarvisGUI:

    def __init__(self, root):
        self.root = root
        root.title('JARVIS Document Assistant')
        root.geometry('980x650')
        root.minsize(760, 620)
        root.configure(bg=BG)
        self.selected = None
        self.names = []
        self.speech_results = queue.Queue()
        self.speaking = False
        self.stop_event = threading.Event()
        self.pending_read = None
        self.closing = False
        self.status = tk.StringVar(value='Ready | Desktop mode')
        self.query = tk.StringVar()
        # The console speech queue is not started in desktop mode.
        # Storage errors are reported by the GUI instead.
        core.speak = lambda text, wait = True: self.status.set(str(text))
        core.load_documents()
        style = ttk.Style(root)
        style.theme_use('clam')
        style.configure('TButton', padding=9, background=PANEL, foreground=FG)
        style.map('TButton', background=[('active', '#345579')], foreground=[('disabled', '#8493a8')])
        sidebar = tk.Frame(root, bg=PANEL, padx=16, pady=18)
        sidebar.pack(side='left', fill='y')
        tk.Label(sidebar, text='JARVIS', font=('Segoe UI', 25, 'bold'), bg=PANEL, fg=ACCENT).pack(anchor='w')
        tk.Label(sidebar, text='Document Assistant', bg=PANEL, fg=FG).pack(anchor='w', pady=(0, 22))
        for label, action in [('New document', self.new), ('Import text file', self.import_file), ('Read aloud', self.read), ('Stop reading', self.stop), ('Restart reading', self.restart), ('Export document', self.export), ('Delete document', self.delete), ('Help / About', self.help), ('Exit', self.close)]:
            button = ttk.Button(sidebar, text=label, command=action)
            button.pack(fill='x', pady=4)
            if label == 'Read aloud': self.read_button = button
            if label == 'Stop reading':
                self.stop_button = button
                button.config(state='disabled')
        main = tk.Frame(root, bg=BG, padx=24, pady=20)
        main.pack(side='left', fill='both', expand=True)
        tk.Label(main, text='Document Dashboard', font=('Segoe UI', 22, 'bold'), bg=BG, fg=FG).pack(anchor='w')
        self.count = tk.Label(main, bg=BG, fg=ACCENT, font=('Segoe UI', 11))
        self.count.pack(anchor='w', pady=(4, 12))
        tk.Label(main, text='Search by name or content', bg=BG, fg=FG).pack(anchor='w')
        search = ttk.Entry(main, textvariable=self.query)
        search.pack(fill='x', pady=(4, 12))
        self.query.trace_add('write', lambda *_: self.refresh())
        self.listbox = tk.Listbox(main, height=7, bg=PANEL, fg=FG, selectbackground='#245c94', selectforeground='white', font=('Segoe UI', 11), exportselection=False)
        self.listbox.pack(fill='x')
        self.listbox.bind('<<ListboxSelect>>', self.select)
        tk.Label(main, text='Document preview', bg=BG, fg=FG, font=('Segoe UI', 12, 'bold')).pack(anchor='w', pady=(12, 4))
        self.preview = tk.Text(main, wrap='word', bg=PANEL, fg=FG, font=('Segoe UI', 11), padx=10, pady=10, state='disabled')
        self.preview.pack(fill='both', expand=True)
        tk.Label(main, textvariable=self.status, bg=BG, fg=ACCENT, anchor='w', wraplength=550).pack(fill='x', pady=(10, 0))
        root.protocol('WM_DELETE_WINDOW', self.close)
        root.after(150, self.poll_speech)
        self.refresh()

    def refresh(self):
        keyword = self.query.get().strip()
        self.names = core.find_matching_documents(keyword) if keyword else list(core.documents)
        self.listbox.delete(0, 'end')
        for name in self.names: self.listbox.insert('end', name)
        if self.selected not in self.names: self.selected = None
        if self.selected is not None:
            index = self.names.index(self.selected)
            self.listbox.selection_set(index)
            self.listbox.see(index)
        self.count.config(text=f'{len(core.documents)} stored documents | {len(self.names)} shown')
        self.show_preview()

    def select(self, event=None):
        indices = self.listbox.curselection()
        self.selected = self.names[indices[0]] if indices else None
        self.show_preview()

    def show_preview(self):
        self.preview.config(state='normal')
        self.preview.delete('1.0', 'end')
        if self.selected is not None:
            self.preview.insert('1.0', core.documents[self.selected])
        self.preview.config(state='disabled')

    def require_selection(self):
        if self.selected not in core.documents:
            messagebox.showinfo('JARVIS', 'Select a document first.', parent=self.root)
            return False
        return True

    def persist(self, previous):
        if core.save_documents(): return True
        core.documents.clear()
        core.documents.update(previous)
        messagebox.showerror('Storage error', 'Unable to save documents. Changes were reverted.', parent=self.root)
        return False

    def store(self, name, content):
        name = name.strip()
        if not name or not content.strip():
            messagebox.showwarning('Invalid document', 'A name and nonempty content are required.', parent=self.root)
            return False
        existing = next((n for n in core.documents if n.casefold() == name.casefold()), None)
        if existing is not None:
            if not messagebox.askyesno('Replace document', f'Replace {existing}?', parent=self.root): return False
            name = existing
        previous = core.documents.copy()
        core.documents[name] = content
        if not self.persist(previous): return False
        self.selected = name
        self.query.set('')
        self.refresh()
        self.status.set(f'Saved: {name}')
        return True

    def new(self):
        dialog = tk.Toplevel(self.root)
        dialog.title('New document')
        dialog.geometry('550x420')
        dialog.transient(self.root)
        dialog.grab_set()
        ttk.Label(dialog, text='Document name').pack(anchor='w', padx=12, pady=5)
        name = ttk.Entry(dialog)
        name.pack(fill='x', padx=12)
        ttk.Label(dialog, text='Document content').pack(anchor='w', padx=12, pady=5)
        content = tk.Text(dialog, wrap='word')
        content.pack(fill='both', expand=True, padx=12, pady=5)

        def save():
            if self.store(name.get(), content.get('1.0', 'end-1c')): dialog.destroy()

        ttk.Button(dialog, text='Save document', command=save).pack(pady=8)
        name.focus_set()

    def import_file(self):
        filename = filedialog.askopenfilename(parent=self.root, filetypes=[('Text files', '*.txt')])
        if not filename: return
        try:
            content = Path(filename).read_text(encoding='utf-8')
        except (OSError, UnicodeError) as error:
            messagebox.showerror('Import error', str(error), parent=self.root)
            return
        name = simpledialog.askstring('Import document', 'Document name:', initialvalue=Path(filename).stem, parent=self.root)
        if name is not None: self.store(name, content)

    def export(self):
        if not self.require_selection(): return
        filename = filedialog.asksaveasfilename(parent=self.root, defaultextension='.txt', filetypes=[('Text files', '*.txt')], confirmoverwrite=False)
        if not filename: return
        path = Path(filename)
        if path.suffix.lower() != '.txt':
            messagebox.showwarning('Export', 'Choose a .txt filename.', parent=self.root)
            return
        # Never allow exporting over the application's storage files.
        if path.resolve() == core.DOCUMENT_FILE.resolve(): return
        overwrite = path.exists()
        if overwrite and not messagebox.askyesno('Overwrite', f'Replace {path.name}?', parent=self.root): return
        if core.export_text_file(core.documents[self.selected], path, overwrite):
            self.status.set(f'Exported: {path}')
        else: messagebox.showerror('Export error', 'Unable to write the selected file.', parent=self.root)

    def delete(self):
        if not self.require_selection(): return
        name = self.selected
        if not messagebox.askyesno('Delete document', f'Delete {name}?', parent=self.root): return
        previous = core.documents.copy()
        del core.documents[name]
        if self.persist(previous):
            self.selected = None
            self.refresh()
            self.status.set(f'Deleted: {name}')

    def read(self):
        if self.speaking or self.closing or not self.require_selection(): return
        self.start_read(core.documents[self.selected])

    def start_read(self, content):
        self.stop_event.clear()
        self.speaking = True
        self.read_button.config(state='disabled')
        self.stop_button.config(state='normal')
        self.status.set('Reading document aloud...')

        def worker():
            error = None
            try:
                for start in range(0, len(content), 850):
                    if self.stop_event.is_set(): break
                    self.speak_chunk(content[start:start + 850])
            except Exception as exc:
                if not self.stop_event.is_set(): error = str(exc)
            finally:
                self.speech_results.put((self.stop_event.is_set(), error))

        threading.Thread(target=worker, daemon=True).start()

    def speak_chunk(self, text):
        """Run native speech in a cancellable child process."""
        env = os.environ.copy()
        options = {}
        if platform.system() == 'Windows':
            env['JARVIS_TTS_TEXT'] = text
            script = (
                'Add-Type -AssemblyName System.Speech; '
                '$voice = New-Object System.Speech.Synthesis.SpeechSynthesizer; '
                '$voice.Rate = 0; $voice.Volume = 100; '
                '$voice.Speak($env:JARVIS_TTS_TEXT); $voice.Dispose();'
            )
            command = ['powershell.exe', '-NoProfile', '-NonInteractive', '-Command', script]
            options['creationflags'] = subprocess.CREATE_NO_WINDOW
        elif platform.system() == 'Darwin' and shutil.which('say'):
            command = ['say', text]
        else:
            speaker = shutil.which('espeak-ng') or shutil.which('espeak')
            if not speaker:
                raise RuntimeError('Install eSpeak for interruptible desktop speech.')
            command = [speaker, '-s', '150', text]
        if self.stop_event.is_set(): return
        with subprocess.Popen(command, env=env, stdout=subprocess.DEVNULL,
                              stderr=subprocess.PIPE, **options) as process:
            try:
                while True:
                    if self.stop_event.is_set(): return
                    try:
                        _, stderr = process.communicate(timeout=0.1)
                        break
                    except subprocess.TimeoutExpired:
                        continue
                if process.returncode and not self.stop_event.is_set():
                    raise RuntimeError(stderr.decode(errors='replace').strip() or 'Speech failed.')
            finally:
                if process.poll() is None:
                    process.kill()
                    process.communicate()

    def stop(self):
        self.pending_read = None
        if self.speaking:
            self.stop_event.set()
            self.status.set('Stopping speech...')

    def restart(self):
        if self.closing or not self.require_selection(): return
        content = core.documents[self.selected]
        if self.speaking:
            self.pending_read = content
            self.stop_event.set()
            self.status.set('Restarting from the beginning...')
        else:
            self.start_read(content)

    def poll_speech(self):
        try:
            stopped, error = self.speech_results.get_nowait()
        except queue.Empty: pass
        else:
            self.speaking = False
            if self.closing:
                self.root.destroy()
                return
            if self.pending_read is not None:
                content = self.pending_read
                self.pending_read = None
                self.start_read(content)
            else:
                self.read_button.config(state='normal')
                self.stop_button.config(state='disabled')
                self.status.set('Speech failed' if error else 'Reading stopped' if stopped else 'Reading complete')
                if error: messagebox.showerror('Speech error', error, parent=self.root)
        self.root.after(100, self.poll_speech)

    def help(self):
        messagebox.showinfo('About JARVIS', 'JARVIS Document Assistant\nIan Martin | Lamar University\n\nSelect a document to preview, read, export or delete it. Use the search field to filter documents. Stop reading interrupts speech; Restart reading begins the selected document again.\n\nVoice-activated commands remain available in the console version. Desktop voice command integration is planned for future development.\n\nStorage: ' + str(core.DOCUMENT_FILE), parent=self.root)

    def close(self):
        self.closing = True
        self.stop()
        if self.speaking: return
        self.root.destroy()


def main():
    if getattr(sys, 'frozen', False):
        core.DOCUMENT_FILE = Path(sys.executable).resolve().with_name('documents.json')
    root = tk.Tk()
    JarvisGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
