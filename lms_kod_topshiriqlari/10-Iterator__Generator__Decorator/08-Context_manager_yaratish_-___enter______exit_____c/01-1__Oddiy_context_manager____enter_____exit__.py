class Manager:
    def __enter__(self):
        print("kirildi")
        return self 
    def __exit__(self, *args):
        print("chiqildi")
with Manager():
    print(input())