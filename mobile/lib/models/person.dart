class Person {
  final int? id;
  final String nom;
  final String prenom;
  final String telephone;
  final bool isFavorite;
  final String avatarColor;

  Person({
    this.id,
    required this.nom,
    required this.prenom,
    required this.telephone,
    this.isFavorite = false,
    this.avatarColor = '4CAF50', // couleur par défaut
  });

  // Convertir JSON en objet
  factory Person.fromJson(Map<String, dynamic> json) {
    return Person(
      id: json['id'],
      nom: json['nom'] ?? '',
      prenom: json['prenom'] ?? '',
      telephone: json['telephone'] ?? '',
      isFavorite: json['is_favorite'] ?? false,
      avatarColor: json['avatar_color'] ?? '4CAF50',
    );
  }

  // Convertir objet en JSON
  Map<String, dynamic> toJson() {
    return {
      if (id != null) 'id': id, // n’envoyer id que si non null
      'nom': nom,
      'prenom': prenom,
      'telephone': telephone,
      'is_favorite': isFavorite,
      'avatar_color': avatarColor,
    };
  }
}
