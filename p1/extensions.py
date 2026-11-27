file_name=input()
mimetype={
         ".gif":"image/gif",
         ".jpg":".image/jpg",
         ".jpeg/jpeg":"image",
         ".png":"image/png",
         ".pdf":"application/pdf",
         ".text":"text/plain",
         ".zip":"application/zip"
         }
if "." in file_name:
    name,file_extension=file_name.split(".",1)
    real_extension="."+file_extension
    if real_extension in mimetype:
        print(mimetype[real_extension])
    else:
        print("Application/octet-stream")