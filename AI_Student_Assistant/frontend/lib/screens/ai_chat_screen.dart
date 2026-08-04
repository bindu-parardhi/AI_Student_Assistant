import 'package:flutter/material.dart';
import '../services/api_service.dart';

class AIChatScreen extends StatefulWidget {
  const AIChatScreen({super.key});

  @override
  State<AIChatScreen> createState() => _AIChatScreenState();
}

class _AIChatScreenState extends State<AIChatScreen> {
  final TextEditingController questionController = TextEditingController();

  String answer = "";
  bool isLoading = false;


  Future<void> askPDF() async {
    setState(() {
      isLoading = true;
    });

    try {
      final result = await ApiService.askPDF(
        questionController.text,
      );

      setState(() {
        answer = result;
      });
    } catch (e) {
      setState(() {
        answer = "Error: $e";
      });
    }

    setState(() {
      isLoading = false;
    });
  }

  // Future<void> askAI() async {
  //   setState(() {
  //     isLoading = true;
  //   });

  //   try {
  //     final result = await ApiService.askAI(
  //       questionController.text,
  //     );

  //     setState(() {
  //       answer = result;
  //     });
  //   } catch (e) {
  //     setState(() {
  //       answer = "Error: $e";
  //     });
  //   }

  //   setState(() {
  //     isLoading = false;
  //   });
  // }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text("AI Chat"),
      ),
      body: Padding(
        padding: const EdgeInsets.all(16),
        child: Column(
          children: [

            TextField(
              controller: questionController,
              decoration: const InputDecoration(
                labelText: "Ask anything",
                border: OutlineInputBorder(),
              ),
            ),

            const SizedBox(height: 20),

            ElevatedButton(
              onPressed: askPDF,
              child: const Text("Ask AI"),
            ),

            const SizedBox(height: 20),

            if (isLoading)
              const CircularProgressIndicator(),

            if (!isLoading)
              Expanded(
                child: SingleChildScrollView(
                  child: Text(
                    answer,
                    style: const TextStyle(fontSize: 16),
                  ),
                ),
              ),
          ],
        ),
      ),
    );
  }
}