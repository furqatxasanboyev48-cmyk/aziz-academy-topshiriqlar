from abc import ABC, abstractmethod
class Report(ABC):
    @abstractmethod
    def generate(self):
        pass
class PdfReport(Report):
    def generate(self):
        return "PDF hisobot"
class HtmlReport(Report):
    def generate(self):
        return "HTML hisobot"
t = input().strip()
r = PdfReport() if t == "pdf" else HtmlReport()
print(r.generate())
    
    