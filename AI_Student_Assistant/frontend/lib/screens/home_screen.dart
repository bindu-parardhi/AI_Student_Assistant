import 'package:flutter/material.dart';
import 'package:flutter_crud_app/screens/update_student_screen.dart';
import '../services/api_service.dart';
import 'add_student_screen.dart';
import 'ai_chat_screen.dart';

class HomeScreen extends StatefulWidget {
  const HomeScreen({super.key});

  @override
  State<HomeScreen> createState() => _HomeScreenState();
}

class _HomeScreenState extends State<HomeScreen> {

  List students = [];

  @override
  void initState() {
    super.initState();
    loadStudents();
  }

  Future<void> loadStudents() async {

    students = await ApiService.getStudents();

    setState(() {});
  }

  @override
  Widget build(BuildContext context) {

    return Scaffold(
     appBar: AppBar(
  title: const Text("Student CRUD App"),
  actions: [
    IconButton(
      icon: const Icon(Icons.smart_toy),
      onPressed: () {
        Navigator.push(
          context,
          MaterialPageRoute(
            builder: (_) => const AIChatScreen(),
          ),
        );
      },
    ),
  ],
),

      body: ListView.builder(

        itemCount: students.length,

        itemBuilder: (context, index) {

          final student = students[index];

         return ListTile(

  onTap: () async {

    await Navigator.push(

      context,

      MaterialPageRoute(

        builder: (context) => UpdateStudentScreen(
          student: student,
        ),

      ),

    );

    loadStudents();

  },

  leading: CircleAvatar(
    child: Text(student["id"].toString()),
  ),

  title: Text(student["name"]),

  subtitle: Text(
    "${student["age"]} - ${student["city"]}",
  ),
  
  trailing: IconButton(
  icon: const Icon(Icons.delete, color: Colors.red),

  onPressed: () async {

    await ApiService.deleteStudent(student["id"]);

    loadStudents();

  },
),

);

        },
      ),
      floatingActionButton: FloatingActionButton(
     onPressed: () async {

  await Navigator.push(
    context,
    MaterialPageRoute(
      builder: (context) => const AddStudentScreen(),
    ),
  );

  loadStudents();

},
  child: const Icon(Icons.add),
),
    );
  }
}