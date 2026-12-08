StegoRSA

Đề cho 1 flag, và 1 image



Đầu tiên coi metadata của image bằng lệnh

*exiftool -image.png*



Ta phát hiện có dòng cmt chứa một mã hex, dịch ra thì nó là một private key -> tạo file key.txt để chứa



Sử dụng private key để giải flag 

*openssl pkeyutl -encrypt -inkey key.txt -in flag.enc -out flag.txt*



cat flag.txt là ra flag 



