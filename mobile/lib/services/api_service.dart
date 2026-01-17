import 'dart:convert';
import 'package:flutter/foundation.dart';
import 'package:http/http.dart' as http;
import '../models/person.dart';

class ApiService {
  static const String baseUrlWeb = 'http://127.0.0.1:8001';
  static const String baseUrlAndroid = 'http://10.0.2.2:8001';

  static String get baseUrl => kIsWeb ? baseUrlWeb : baseUrlAndroid;

  // Récupérer tous les contacts
  static Future<List<Person>> getPersons() async {
    final response = await http.get(
      Uri.parse('$baseUrl/personnes'),
      headers: {'Accept': 'application/json'},
    );

    if (response.statusCode == 200) {
      List<dynamic> data = json.decode(response.body);
      return data.map((json) => Person.fromJson(json)).toList();
    } else {
      throw Exception('Erreur serveur: ${response.statusCode}');
    }
  }

  // Ajouter un contact
  static Future<Person> addPerson(Person person) async {
    final response = await http.post(
      Uri.parse('$baseUrl/personnes'),
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
      },
      body: json.encode({
        'nom': person.nom,
        'prenom': person.prenom,
        'telephone': person.telephone,
        'is_favorite': person.isFavorite,
        'avatar_color': person.avatarColor,
      }),
    );

    if (response.statusCode == 200 || response.statusCode == 201) {
      return Person.fromJson(json.decode(response.body));
    } else {
      final errorData = json.decode(response.body);
      throw Exception(errorData['detail'] ?? 'Erreur lors de l\'ajout');
    }
  }

  // Supprimer un contact
  static Future<void> deletePerson(int id) async {
    final response = await http.delete(Uri.parse('$baseUrl/personnes/$id'));
    if (response.statusCode != 200) {
      throw Exception('Erreur lors de la suppression');
    }
  }

  // Mettre à jour un contact
  static Future<Person> updatePerson(int id, Map<String, dynamic> data) async {
    final response = await http.put(
      Uri.parse('$baseUrl/personnes/$id'),
      headers: {'Content-Type': 'application/json'},
      body: json.encode(data),
    );

    if (response.statusCode == 200) {
      return Person.fromJson(json.decode(response.body));
    } else {
      throw Exception('Erreur lors de la mise à jour');
    }
  }

  // Basculer favoris
  static Future<Person> toggleFavorite(int id, bool isFavorite) async {
    return updatePerson(id, {'is_favorite': isFavorite});
  }
}
