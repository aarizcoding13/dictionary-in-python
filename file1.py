#dictionary of students (id )
student_data  = {
"id1":{"name": "sara","class":"V","subjects":"english,math,science"},
"id2":{"name": "david","class":"V","subjects":"english,math,science"},
"id3":{"name": "sara","class":"V","subjects":"english,math,science"},
"id4":{"name": "Aariz","class":"V","subjects":"english,math,science"}
}
result = {}
seen_keys = []
for studentid , details in student_data.items():
    unique_key = (details["name"],details["class"],details["subjects"])
    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result[studentid]=details

for k , v in result.items():
    print(k ,":", v)