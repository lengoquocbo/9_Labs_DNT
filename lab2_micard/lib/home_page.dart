import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

class HomePage extends StatefulWidget {
  const HomePage({super.key});

  @override
  State<HomePage> createState() => _HomePageState();
}

class _HomePageState extends State<HomePage> {
  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: Colors.grey,
      body: SafeArea(child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          CircleAvatar(
            radius: 50,
            backgroundImage: const AssetImage('assets/images/avatar.jpg'),
          ),
          Text('LE NGO QUOC BO',
              style: GoogleFonts.lato(
                textStyle: Theme.of(context).textTheme.displayLarge,
                fontSize: 24,
                fontWeight: FontWeight.w700,
                fontStyle: FontStyle.italic,
              )),
          Text('Mobile developer',
          style: GoogleFonts.lato(
            textStyle: Theme.of(context).textTheme.displayLarge,
            fontSize: 13,
            fontWeight: FontWeight.w500,
          )),
          const SizedBox(
            height: 10,
          ),
          Card(
             child: ListTile(
               leading: const Icon(Icons.phone),
               title:const Text('0382463992')
             ),
          ),
          Card(
            child: ListTile(
              leading: const Icon(Icons.email),
              title: const Text('bolnq.23itb@vku.udn.vn')
            ),
          )
        ],
      )),
    );
  }
}
