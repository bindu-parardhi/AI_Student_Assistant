import 'dart:convert';
import 'package:http/http.dart' as http;

class ApiService {

  static const String baseUrl = "http://127.0.0.1:8000";

  static Future<List<dynamic>> getStudents() async {

    final response = await http.get(
      Uri.parse("$baseUrl/students"),
    );

    if (response.statusCode == 200) {

      final data = jsonDecode(response.body);

      return data["students"];

    } else {

      throw Exception("Failed to load students");

    }
  }

  static Future<void> addStudent(
    int id,
    String name,
    int age,
    String city,
) async {

  final response = await http.post(

    Uri.parse("$baseUrl/student"),

    headers: {
      "Content-Type": "application/json",
    },

    body: jsonEncode({

      "id": id,
      "name": name,
      "age": age,
      "city": city,

    }),
  );

  if (response.statusCode != 200) {
    throw Exception("Failed to add student");
  }
}

static Future<void> updateStudent(
  int id,
  String name,
  int age,
  String city,
) async {

  final response = await http.put(

    Uri.parse("$baseUrl/student/$id"),

    headers: {
      "Content-Type": "application/json",
    },

    body: jsonEncode({
      "id": id,
      "name": name,
      "age": age,
      "city": city,
    }),
  );

  if (response.statusCode != 200) {
    throw Exception("Failed to update student");
  }
}

static Future<void> deleteStudent(int id) async {

  final response = await http.delete(
    Uri.parse("$baseUrl/student/$id"),
  );

  if (response.statusCode != 200) {
    throw Exception("Failed to delete student");
  }
}

// static Future<String> askAI(String question) async {
//   final response = await http.get(
//     Uri.parse("$baseUrl/ask-ai?question=$question"),
//   );

//   if (response.statusCode == 200) {
//     final data = jsonDecode(response.body);
//     return data["answer"];
//   } else {
//     throw Exception("Failed to get AI response");
//   }
// }


static Future<String> askPDF(String question) async {
  final response = await http.get(
    Uri.parse("$baseUrl/chat-with-pdf?question=$question"),
  );

  if (response.statusCode == 200) {
    final data = jsonDecode(response.body);
    return data["answer"];
  } else {
    throw Exception("Failed to get AI response");
  }
}

}