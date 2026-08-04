import 'package:flutter/material.dart';
import '../services/api_service.dart';

class UpdateStudentScreen extends StatefulWidget {

  final Map student;

  const UpdateStudentScreen({
    super.key,
    required this.student,
  });

  @override
  State<UpdateStudentScreen> createState() =>
      _UpdateStudentScreenState();
}

class _UpdateStudentScreenState
    extends State<UpdateStudentScreen> {

  late TextEditingController idController;
  late TextEditingController nameController;
  late TextEditingController ageController;
  late TextEditingController cityController;

  @override
  void initState() {
    super.initState();

    idController = TextEditingController(
      text: widget.student["id"].toString(),
    );

    nameController = TextEditingController(
      text: widget.student["name"],
    );

    ageController = TextEditingController(
      text: widget.student["age"].toString(),
    );

    cityController = TextEditingController(
      text: widget.student["city"],
    );
  }

  @override
  Widget build(BuildContext context) {

    return Scaffold(
      appBar: AppBar(
        title: const Text("Update Student"),
      ),

      body: Padding(
        padding: const EdgeInsets.all(16),

        child: Column(

          children: [

            TextField(
              controller: idController,
              readOnly: true,
            ),

            const SizedBox(height: 15),

            TextField(
              controller: nameController,
            ),

            const SizedBox(height: 15),

            TextField(
              controller: ageController,
            ),

            const SizedBox(height: 15),

            TextField(
              controller: cityController,
            ),

            const SizedBox(height: 25),

            ElevatedButton(

              onPressed: () async {

                await ApiService.updateStudent(

                  int.parse(idController.text),

                  nameController.text,

                  int.parse(ageController.text),

                  cityController.text,

                );

                Navigator.pop(context);

              },

              child: const Text("Update Student"),

            )

          ],

        ),

      ),

    );
  }
}