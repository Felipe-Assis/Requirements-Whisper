window.RW_VISUAL = {
  "schema_version": 1,
  "generated_utc": "2026-11-09T15:07:40.970692+00:00",
  "source_repo": "C:\\Users\\Felipe\\Documents\\GitHub\\Renpy Projects\\Requirements-Whisper",
  "game_root": "C:\\Users\\Felipe\\Documents\\GitHub\\Renpy Projects\\Requirements-Whisper\\game",
  "source_commit": "d6b9403b341b700b5cc899c1b53a4928ea640cfa",
  "method": "Read-only source parsing with Python ast and regex; PNG headers and SHA-256; no RenPy execution, imports, backend inspection or GUI.",
  "limitations": [
    "Filename pose/expression labels do not establish alternative outfits.",
    "Unmapped portrait files are listed as files, not invented image aliases.",
    "Character comment calling Startup/Corporate art placeholders may be stale; manifest records declarations and actual files without declaring production readiness.",
    "Physical files and aliases are counted separately."
  ],
  "counts": {
    "characters": 29,
    "characters_from_data_characters": 23,
    "characters_without_visual_asset": 6,
    "character_png_files": 88,
    "background_png_files_excluding_transitions": 32,
    "transition_png_files": 6,
    "map_place_png_files": 12,
    "map_icon_png_files": 8,
    "item_png_files": 13,
    "unique_inventory_paths": 161
  },
  "routes": {
    "saude": {
      "empresa": "Instituto XX",
      "produto": "ByeByeFumo",
      "team": [
        "developer_ai",
        "developer_coding",
        "developer_management",
        "developer_requirements",
        "developer_quality",
        "developer_project",
        "developer_security",
        "developer_test"
      ],
      "stakeholders": [
        "doutora_1",
        "doutora_2"
      ],
      "contacts_order": [
        "developer_ai",
        "developer_requirements",
        "developer_coding",
        "developer_management",
        "developer_quality",
        "developer_project",
        "developer_security",
        "developer_test",
        "doutora_1",
        "doutora_2"
      ],
      "stakeholders_manuais": true
    },
    "startup": {
      "empresa": "Trocado",
      "produto": "app Trocado",
      "team": [
        "st_mentora",
        "st_techlead",
        "st_mobile",
        "st_qualidade"
      ],
      "stakeholders": [
        "st_ceo",
        "st_estudante"
      ],
      "contacts_order": [
        "st_mentora",
        "st_techlead",
        "st_mobile",
        "st_qualidade",
        "st_ceo",
        "st_estudante"
      ],
      "stakeholders_manuais": false
    },
    "corporativo": {
      "empresa": "Grupo Vértice",
      "produto": "SGC",
      "team": [
        "co_mentora",
        "co_legado",
        "co_dev",
        "co_qualidade"
      ],
      "stakeholders": [
        "co_supervisora",
        "co_solicitante"
      ],
      "contacts_order": [
        "co_mentora",
        "co_legado",
        "co_dev",
        "co_qualidade",
        "co_supervisora",
        "co_solicitante"
      ],
      "stakeholders_manuais": false
    }
  },
  "characters": [
    {
      "id": "developer_test",
      "name": "César",
      "color": "#4CA3FF",
      "image_tag": "developer_test",
      "source": {
        "path": "data/characters.rpy",
        "line": 11
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_test/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 105
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/developer_test/confident.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 106
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/developer_test/confident.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 107
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/developer_test/enthusiastic.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 108
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/developer_test/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 109
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_test/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 110
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_test/confident.png",
          "bytes": 831356,
          "sha256": "fad790a2cc87900d0ad6f32656ecf4124ba763793030fdeb98eb50f34f95da09",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "confident",
          "mapped_attributes": [
            "confident",
            "positive"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_test/enthusiastic.png",
          "bytes": 854916,
          "sha256": "74147a4ab4c29fe0c4ac37a248d426819cd313d060ef8e0c875bca98b200e006",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "enthusiastic",
          "mapped_attributes": [
            "enthusiastic"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_test/portrait.png",
          "bytes": 198858,
          "sha256": "6b8d63d2757e731493e2b99ab9f5889f37439ebee0b93df00125951702129f18",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_test/serious.png",
          "bytes": 752806,
          "sha256": "99cbef64e7bd4d14288f84d9a0d94b0205d4b8dfde57e8c0ad01ffa618754c49",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_test/thinking.png",
          "bytes": 759792,
          "sha256": "9b576a4291442e71a9056ba13f6dbffd435a3b4ba9e48317fccc443d61b837ba",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_test/confident.png",
          "attributes": [
            "confident",
            "positive"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_test/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "developer_coding",
      "name": "Joseph",
      "color": "#B8B8B8",
      "image_tag": "developer_coding",
      "source": {
        "path": "data/characters.rpy",
        "line": 12
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_coding/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 58
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/developer_coding/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 59
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/developer_coding/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 60
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/developer_coding/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 61
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_coding/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 62
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_coding/neutral.png",
          "bytes": 748489,
          "sha256": "b1fabdfa463bddea492f1a6f8d924e5ed9454a42ad8145e706abc763150a7c3d",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_coding/portrait.png",
          "bytes": 195438,
          "sha256": "b2e06403fd1bf64ba6a4ce91120ce00d21015e925948340129f04f2f04cdf929",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_coding/serious.png",
          "bytes": 768208,
          "sha256": "265cface91f822f76f6d8182089f146c78f000434993dc4ce85c9f92de39fd26",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_coding/thinking.png",
          "bytes": 755603,
          "sha256": "8c790a2e7c02eafcf952f6ee6829d6f25a789b928d269cbde86aaeedaef8d38f",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_coding/neutral.png",
          "attributes": [
            "neutral",
            "positive"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_coding/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "developer_management",
      "name": "Robert",
      "color": "#FFA500",
      "image_tag": "developer_management",
      "source": {
        "path": "data/characters.rpy",
        "line": 13
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_management/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 65
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/developer_management/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 66
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_management/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 67
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/developer_management/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 69
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/developer_management/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 70
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_management/portrait.png",
          "bytes": 201344,
          "sha256": "a0d64e4bcc9a9aac66fc74a576d22ae5b174c052e2b7135aecc554aadf173fc1",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_management/serious.png",
          "bytes": 824505,
          "sha256": "1ad3161f1f8e914db0711fcd51e39bd4b8f486fa15dbd29717ada2e008ee13df",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_management/thinking.png",
          "bytes": 776749,
          "sha256": "7a88eb1ffbb1ad0c4631b81d8e63c341b9e89c7714fe8f7670ff1cc6e950e777",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking",
            "positive",
            "enthusiastic"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_management/thinking.png",
          "attributes": [
            "thinking",
            "positive",
            "enthusiastic"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_management/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "developer_requirements",
      "name": "Emily",
      "color": "#FF70A6",
      "image_tag": "developer_requirements",
      "source": {
        "path": "data/characters.rpy",
        "line": 14
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_requirements/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 90
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/developer_requirements/enthusiastic.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 91
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/developer_requirements/enthusiastic.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 92
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/developer_requirements/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 93
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/developer_requirements/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 94
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_requirements/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 95
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_requirements/enthusiastic.png",
          "bytes": 814685,
          "sha256": "59568f0f1bd002cf6dddf024b485348686924e4637a5a50d49c6ad0b42a747ea",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "enthusiastic",
          "mapped_attributes": [
            "enthusiastic",
            "positive"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_requirements/neutral.png",
          "bytes": 822374,
          "sha256": "70b239b9d3a779ef5c5d2f4354eac14c24f5c7829e4a11a2dd1198c67cd3348f",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_requirements/portrait.png",
          "bytes": 205254,
          "sha256": "5846f5a36350c76a8e517ea6d522d8e1e95ba94c72de575b0c1d3f28b65c6b25",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_requirements/serious.png",
          "bytes": 741045,
          "sha256": "9748c58e7a47ebed57448acefd62c92f798ec32fb2d3bfa146d571fda06fb62a",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_requirements/thinking.png",
          "bytes": 759928,
          "sha256": "e5f5a85326789d542a0614bf3cc9bc293bc56a8e7645d255c2b21db2ab26bc98",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_requirements/enthusiastic.png",
          "attributes": [
            "enthusiastic",
            "positive"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_requirements/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "developer_ai",
      "name": "Lucas",
      "color": "#7DE2D1",
      "image_tag": "developer_ai",
      "source": {
        "path": "data/characters.rpy",
        "line": 16
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_ai/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 50
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/developer_ai/concentrated.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 51
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/developer_ai/positive.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 52
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_ai/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 53
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/developer_ai/positive.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 55
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_ai/concentrated.png",
          "bytes": 768953,
          "sha256": "383b0b539a548b94ae6722c33903962fac228e67b8a3163176433e2aff8379df",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "concentrated",
          "mapped_attributes": [
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_ai/portrait.png",
          "bytes": 221405,
          "sha256": "7b028bed440bfb8c7e17e9ed674e34b6434136b8c6722745ccb557ecb3e19704",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_ai/positive.png",
          "bytes": 825542,
          "sha256": "650e695c97362768d54152d03233346c7523c3bb139b8b399c71d86ac3defa9e",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "positive",
          "mapped_attributes": [
            "positive",
            "enthusiastic"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_ai/thinking.png",
          "bytes": 795452,
          "sha256": "1a8fe512490014da94f4a212834775e5cccd86bb942ebc9079fad12f38a38f2b",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_ai/positive.png",
          "attributes": [
            "positive",
            "enthusiastic"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_ai/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "developer_quality",
      "name": "Daiana",
      "color": "#F3C262",
      "image_tag": "developer_quality",
      "source": {
        "path": "data/characters.rpy",
        "line": 17
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_quality/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 82
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/developer_quality/positive.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 83
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/developer_quality/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 84
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_quality/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 85
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/developer_quality/positive.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 87
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_quality/portrait.png",
          "bytes": 243124,
          "sha256": "74d5415ef8c3f82c9aeecb0aa7fd747bac33f836e2e719b862143d41dba0a2c5",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_quality/positive.png",
          "bytes": 847615,
          "sha256": "a8dca212b4c14a210b361fbeaf9d13a333421c4ecfbf4e5da3a8b9f1a520f3b4",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "positive",
          "mapped_attributes": [
            "positive",
            "enthusiastic"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_quality/serious.png",
          "bytes": 795209,
          "sha256": "244674b00b2bcdaf8f5e35d0a8719588225e9383b274fa671434f2687a2b2be8",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_quality/thinking.png",
          "bytes": 739121,
          "sha256": "e5d343a1ae222bef711446f5a4a372b8a20ff33284e8bcc19d7939fc099c2a16",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_quality/positive.png",
          "attributes": [
            "positive",
            "enthusiastic"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_quality/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "developer_project",
      "name": "Heitor",
      "color": "#A377FF",
      "image_tag": "developer_project",
      "source": {
        "path": "data/characters.rpy",
        "line": 18
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_project/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 73
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/developer_project/confident.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 74
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/developer_project/confident.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 75
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/developer_project/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 76
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_project/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 77
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/developer_project/confident.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 79
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_project/confident.png",
          "bytes": 694780,
          "sha256": "5e4933ea70ad93b1ac2e029c78970faaa4cdd1870e7c8f7d359fe0acaac4155b",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "confident",
          "mapped_attributes": [
            "confident",
            "neutral",
            "positive"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_project/portrait.png",
          "bytes": 181321,
          "sha256": "be2993088cd7f8d5d60e81a0c17ea0e6e969eca27f92754e93d022459981c91a",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_project/serious.png",
          "bytes": 632167,
          "sha256": "2e7b57aae6a164c6adaebf10c678d33068de99777fa57c173cab7a3463274b5a",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_project/thinking.png",
          "bytes": 676577,
          "sha256": "330d65fe241363e4a3d2fc5d387f6db4d231175f77bffd70620218c25558172a",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_project/confident.png",
          "attributes": [
            "confident",
            "neutral",
            "positive"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_project/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "developer_security",
      "name": "Mateus",
      "color": "#7E9B8A",
      "image_tag": "developer_security",
      "source": {
        "path": "data/characters.rpy",
        "line": 19
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/developer_security/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 98
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/developer_security/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 99
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/developer_security/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 100
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/developer_security/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 102
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/developer_security/portrait.png",
          "bytes": 167075,
          "sha256": "ffecb888f777d9312eaad025cc67f0e4290ab719ccc5b9984593d29b26dd7301",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_security/serious.png",
          "bytes": 669237,
          "sha256": "91fca18b9d4f377403211bdbe06113eb212ed4174969d96df51ccfac21a08f78",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/developer_security/thinking.png",
          "bytes": 725337,
          "sha256": "8ced56e89ef09f7bd24569b86a67795c4acc8813d48666fc749b3f3e85c15c21",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking",
            "enthusiastic"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/developer_security/thinking.png",
          "attributes": [
            "thinking",
            "enthusiastic"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/developer_security/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "npc_roommate",
      "name": "Colega de República",
      "color": "#8EC07C",
      "image_tag": "npc_roommate",
      "source": {
        "path": "data/characters.rpy",
        "line": 22
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "roommate",
          "evidence": "story/act1_descoberta/scene_4_retorno_casa.rpy"
        },
        {
          "route": "startup",
          "role": "roommate",
          "evidence": "story/rota_startup/st_03_casa_sem1.rpy"
        },
        {
          "route": "corporativo",
          "role": "roommate",
          "evidence": "story/rota_corporativo/co_03_casa_sem1.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "neutral",
          "path": "images/characters/amigo/base.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 31
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/amigo/base.png",
          "bytes": 810875,
          "sha256": "382553345869d4c4718b043f1d1c1273fcf8c1fab653fbf8d59ffd8668e06c73",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "base",
          "mapped_attributes": [
            "neutral"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/amigo/portrait.png",
          "bytes": 228001,
          "sha256": "1f91edb63201768cf6dacc1455b4dc62ffb0fb6c8dcec8fe60950b72dfa8ee8c",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [],
          "mapped_in_characters_rpy": false
        }
      ],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/amigo/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "doutora_1",
      "name": "Dra. Michelle",
      "color": "#B45F06",
      "image_tag": "doutora_1",
      "source": {
        "path": "data/characters.rpy",
        "line": 24
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "stakeholder",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/doutora_1/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 34
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/doutora_1/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 35
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/doutora_1/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 36
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/doutora_1/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 37
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/doutora_1/positive.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 38
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/doutora_1/neutral.png",
          "bytes": 956475,
          "sha256": "b581d167e2d06265341dbe191d191aa0c9879fa9131f7da38c613ff8889ece2e",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_1/portrait.png",
          "bytes": 257827,
          "sha256": "197d724a5637eb00d2f075bda805f493afd47e1b48047cdacfa888d5937bb67e",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_1/positive.png",
          "bytes": 969984,
          "sha256": "d9c3d004a038fb9b4855b4ee1621677528f1068d6a77e9102f86de1ae9589511",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "positive",
          "mapped_attributes": [
            "positive"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_1/serious.png",
          "bytes": 847439,
          "sha256": "435314497bedb6266cdebcec1eb35c2c54c50d5e9b39bf0082b5cb9b6a92b08f",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_1/thinking.png",
          "bytes": 890061,
          "sha256": "a69c7a35bed54219731bf1924949332e83d1d01a2e2dd32fb32238c71277aa6c",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/doutora_1/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "doutora_2",
      "name": "Dra. Nathalia",
      "color": "#4CAF50",
      "image_tag": "doutora_2",
      "source": {
        "path": "data/characters.rpy",
        "line": 25
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "stakeholder",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/doutora_2/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 41
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/doutora_2/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 42
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/doutora_2/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 43
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/doutora_2/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 44
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/doutora_2/positive.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 45
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/doutora_2/neutral.png",
          "bytes": 831268,
          "sha256": "8846b1f408931e67a4f807dbe7d330c09958b2ae2b595d0a12c713a9f89928bb",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_2/portrait.png",
          "bytes": 234174,
          "sha256": "90efa26e7525f31ac0816bdbbd7f98df83bb4fd39ca84241034368e6e8eb576b",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_2/positive.png",
          "bytes": 791344,
          "sha256": "ae91801374ff92cf06b4a69aec5bb833044a5a3bed8479ffd55e8626c0c06696",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "positive",
          "mapped_attributes": [
            "positive"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_2/serious.png",
          "bytes": 784387,
          "sha256": "cc7b1f0aa0ecbdb5cbe1e8c3ebd40c6b825f5b723e1494413e03a163ea90d0b2",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/doutora_2/thinking.png",
          "bytes": 754889,
          "sha256": "fbcc37014ef921ff63bcf367a808c9ca6b1e5d42ddd186007d2b4517b5b3bf68",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/doutora_2/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "st_mentora",
      "name": "Tainá",
      "color": "#FF8A5B",
      "image_tag": "st_mentora",
      "source": {
        "path": "data/characters.rpy",
        "line": 120
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/st_mentora/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 134
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/st_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 135
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/st_mentora/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 136
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/st_mentora/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 137
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/st_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 139
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/st_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 140
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/st_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 141
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/st_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 142
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/st_mentora/neutral.png",
          "bytes": 817084,
          "sha256": "65c7ca030833b76d875bd2cb8c5d126ec8e948b0f4de54ec8f14c38190c9a7a9",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_mentora/portrait.png",
          "bytes": 199398,
          "sha256": "e6ab64d818714c13dbf804f814784c13bba8d2a3a03ed4a5f840f5b17cfd822e",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_mentora/serious.png",
          "bytes": 730143,
          "sha256": "554e82b49bbe6832abfa4e0369e0d4fddca109db87319afcedc293d4ddb7c489",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_mentora/thinking.png",
          "bytes": 755108,
          "sha256": "a136078cce945b5cc6bfa7d44f40fce0ea1a4af691aea0cf3c32433f9958c2eb",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/st_mentora/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/st_mentora/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "st_techlead",
      "name": "Otávio",
      "color": "#9ACD32",
      "image_tag": "st_techlead",
      "source": {
        "path": "data/characters.rpy",
        "line": 121
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/st_techlead/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 145
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/st_techlead/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 146
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/st_techlead/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 147
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/st_techlead/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 148
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/st_techlead/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 150
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/st_techlead/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 151
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/st_techlead/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 152
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/st_techlead/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 153
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/st_techlead/neutral.png",
          "bytes": 821331,
          "sha256": "576a6844dc846fd699eef69a56a8460fb97056a1c9b78b70e61c362e94d88b4e",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_techlead/portrait.png",
          "bytes": 207881,
          "sha256": "7dd253fff17a1aae525dcf2e91038a599ee46255f7de9c013656eee188bd26d6",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_techlead/serious.png",
          "bytes": 746440,
          "sha256": "a61a4daa31c2f0a1c50e745db437269b04145362d6dd31f2a1edaf0c9bfaec28",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_techlead/thinking.png",
          "bytes": 751759,
          "sha256": "ed5c48dbe38c7455207fb4a1303de1d9f3be65f9e8603682060c508f172a9bc6",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/st_techlead/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/st_techlead/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "st_mobile",
      "name": "Davi",
      "color": "#5BC0EB",
      "image_tag": "st_mobile",
      "source": {
        "path": "data/characters.rpy",
        "line": 122
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/st_mobile/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 156
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/st_mobile/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 157
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/st_mobile/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 158
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/st_mobile/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 159
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/st_mobile/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 161
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/st_mobile/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 162
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/st_mobile/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 163
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/st_mobile/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 164
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/st_mobile/neutral.png",
          "bytes": 992387,
          "sha256": "bbe72116334beb2ac493f06fb0f530376135faceeae71759f5acae1dacda0263",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_mobile/portrait.png",
          "bytes": 234870,
          "sha256": "1649dbb77bda7fec49451a107ba10d5e4c2323aa37c17f057d1ed16cbec81ccc",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_mobile/serious.png",
          "bytes": 888880,
          "sha256": "6fdadb80e8a4f86340a8be9b27d6055c9d7aa394c94fb7915bb2bd7489174542",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_mobile/thinking.png",
          "bytes": 902138,
          "sha256": "0690739649cdb21e082e6e558511b149d9b47ab8c3ed005bf120dc9f7e8c3b61",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/st_mobile/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/st_mobile/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "st_qualidade",
      "name": "Lorena",
      "color": "#E05FD0",
      "image_tag": "st_qualidade",
      "source": {
        "path": "data/characters.rpy",
        "line": 123
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/st_qualidade/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 167
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/st_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 168
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/st_qualidade/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 169
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/st_qualidade/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 170
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/st_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 172
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/st_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 173
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/st_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 174
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/st_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 175
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/st_qualidade/neutral.png",
          "bytes": 961704,
          "sha256": "583e845d5e616f7a5251289152c6893bc5eb99890b15029d568e08f5c8d5b280",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_qualidade/portrait.png",
          "bytes": 286095,
          "sha256": "d392618e012209ff33b49bc3dc361249c01ea0df486e787e3cd6594cac75caa0",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_qualidade/serious.png",
          "bytes": 935412,
          "sha256": "1ab98c1c2187bad81bc3100cef0156b043f53d077a1c46bcfa8f8d1050feaf7b",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_qualidade/thinking.png",
          "bytes": 972125,
          "sha256": "7c34fb41b5e86ea86765781d98e8e963337b2fe5cd95f46f6fa1e801ea5d0a6f",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/st_qualidade/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/st_qualidade/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "st_ceo",
      "name": "Vinícius",
      "color": "#F4D35E",
      "image_tag": "st_ceo",
      "source": {
        "path": "data/characters.rpy",
        "line": 124
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "stakeholder",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/st_ceo/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 178
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/st_ceo/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 179
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/st_ceo/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 180
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/st_ceo/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 182
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/st_ceo/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 183
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/st_ceo/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 184
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/st_ceo/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 185
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/st_ceo/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 186
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/st_ceo/neutral.png",
          "bytes": 783000,
          "sha256": "7bc2d586d77343d5ab57434e797f4da30b42a8c7d70e2c32519909d6cba32074",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_ceo/portrait.png",
          "bytes": 214205,
          "sha256": "9beafc61370b52f3891e94ecd0bb99b3aa218604cc7c058a6b387c1f5744c0b8",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_ceo/thinking.png",
          "bytes": 695393,
          "sha256": "3e1390f9ce998328a8b37a2eb68b460bfe6777ea4c2a99bca5f58602267ffcbb",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking",
            "serious"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/st_ceo/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        },
        {
          "path": "images/characters/st_ceo/thinking.png",
          "attributes": [
            "thinking",
            "serious"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/st_ceo/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "st_estudante",
      "name": "Bia",
      "color": "#8DD694",
      "image_tag": "st_estudante",
      "source": {
        "path": "data/characters.rpy",
        "line": 125
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "stakeholder",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/st_estudante/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 189
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/st_estudante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 190
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/st_estudante/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 191
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/st_estudante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 193
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/st_estudante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 194
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/st_estudante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 195
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/st_estudante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 196
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/st_estudante/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 197
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/st_estudante/neutral.png",
          "bytes": 863125,
          "sha256": "1357477391d18ffabaaf747a6929d8efdd0dafe0eb76e9aed0322f5861ef30e4",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_estudante/portrait.png",
          "bytes": 231899,
          "sha256": "de3753d74905244e891624ed31e7b879c349613b75314c9a8842b55a0ed5ccc2",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/st_estudante/thinking.png",
          "bytes": 832449,
          "sha256": "6e24f2f1c7a058a009b1a9bec5535f4e91735c1246bd45725e74059c89012219",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking",
            "serious"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/st_estudante/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        },
        {
          "path": "images/characters/st_estudante/thinking.png",
          "attributes": [
            "thinking",
            "serious"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/st_estudante/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "co_mentora",
      "name": "Valéria",
      "color": "#E86A5C",
      "image_tag": "co_mentora",
      "source": {
        "path": "data/characters.rpy",
        "line": 126
      },
      "route_memberships": [
        {
          "route": "corporativo",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/co_mentora/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 200
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/co_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 201
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/co_mentora/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 202
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/co_mentora/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 203
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/co_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 205
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/co_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 206
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/co_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 207
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/co_mentora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 208
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/co_mentora/neutral.png",
          "bytes": 721903,
          "sha256": "9ae5e7fb5f161a3eddd1f4b619df76ececcea451047c25e2db52c15ad2a18286",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_mentora/portrait.png",
          "bytes": 218671,
          "sha256": "bf9668e0cff0711add1cef574b06651b9e93231ae2062d469f84a36282d51814",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_mentora/serious.png",
          "bytes": 640366,
          "sha256": "40a440a9f0fe265453c39f712537f8c26e64b94cfce0b988658e79cbe63fc29d",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_mentora/thinking.png",
          "bytes": 664939,
          "sha256": "6d49e3479d086a4b8d11cbf0b481f85e647831e7f0ff377673aaf3e856c5e319",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/co_mentora/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/co_mentora/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "co_legado",
      "name": "Jorge",
      "color": "#C9A27E",
      "image_tag": "co_legado",
      "source": {
        "path": "data/characters.rpy",
        "line": 127
      },
      "route_memberships": [
        {
          "route": "corporativo",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/co_legado/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 211
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/co_legado/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 212
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/co_legado/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 213
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/co_legado/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 214
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/co_legado/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 216
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/co_legado/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 217
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/co_legado/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 218
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/co_legado/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 219
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/co_legado/neutral.png",
          "bytes": 923414,
          "sha256": "7e9035bc18d178e00bde2f2101a84a62d680bf19e77285544b06a89d29cbc924",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_legado/portrait.png",
          "bytes": 245770,
          "sha256": "9c6bd76a33779e46107a1d0d97ccd50a2c1652f18b1e3d9935f965ae7e8bbd32",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_legado/serious.png",
          "bytes": 870622,
          "sha256": "a0d8a6bed6552ab8cf271d5256b493e4787ad5ea96550b5e08c47a0d7678f313",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_legado/thinking.png",
          "bytes": 950955,
          "sha256": "42df9ea73418b0134a390509d5d23d1585568dff50542adeff58096aa552576f",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/co_legado/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/co_legado/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "co_dev",
      "name": "Kauã",
      "color": "#8FD14F",
      "image_tag": "co_dev",
      "source": {
        "path": "data/characters.rpy",
        "line": 128
      },
      "route_memberships": [
        {
          "route": "corporativo",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/co_dev/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 222
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/co_dev/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 223
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/co_dev/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 224
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/co_dev/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 225
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/co_dev/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 227
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/co_dev/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 228
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/co_dev/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 229
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/co_dev/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 230
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/co_dev/neutral.png",
          "bytes": 898145,
          "sha256": "37fcb470d3f787de30852aa2efef47c6da47658e9038cb29cae590c7b2788712",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_dev/portrait.png",
          "bytes": 266942,
          "sha256": "4cb8344ca0efe962936a84546e58687014023dfa6e17f3c6291a9a9135627118",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_dev/serious.png",
          "bytes": 807298,
          "sha256": "aa0a7243ee1f47d59b83f12c066b056408847c7dbb35a16a62806b5593128dc6",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_dev/thinking.png",
          "bytes": 882054,
          "sha256": "69edad16de760873a93337d26945e7539910f7299810670793e189e21d93252b",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/co_dev/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/co_dev/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "co_qualidade",
      "name": "Ingrid",
      "color": "#9BB8F0",
      "image_tag": "co_qualidade",
      "source": {
        "path": "data/characters.rpy",
        "line": 129
      },
      "route_memberships": [
        {
          "route": "corporativo",
          "role": "team",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/co_qualidade/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 233
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/co_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 234
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/co_qualidade/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 235
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/co_qualidade/serious.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 236
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/co_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 238
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/co_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 239
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/co_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 240
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/co_qualidade/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 241
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/co_qualidade/neutral.png",
          "bytes": 984963,
          "sha256": "9449efe9da51082938705f060f9a02be66d7bfc40af9fb343cb4c809014cb7a9",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_qualidade/portrait.png",
          "bytes": 257800,
          "sha256": "fb4a2fa03b47bd0cc7be0bb20707b43eaad73357937cc4335e64932e99533796",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_qualidade/serious.png",
          "bytes": 805830,
          "sha256": "0ea1d7dab4ab53d46ce140dec12d79f831b898f1116cd0293d4f4f5331d5f4fc",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "serious",
          "mapped_attributes": [
            "serious"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_qualidade/thinking.png",
          "bytes": 887154,
          "sha256": "9037aefd92120bfc993189b3a1283c3c07aab400c5fae983b0b6e7ace127c782",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/co_qualidade/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/co_qualidade/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "co_supervisora",
      "name": "Rosângela",
      "color": "#D98FD0",
      "image_tag": "co_supervisora",
      "source": {
        "path": "data/characters.rpy",
        "line": 130
      },
      "route_memberships": [
        {
          "route": "corporativo",
          "role": "stakeholder",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/co_supervisora/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 244
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/co_supervisora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 245
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/co_supervisora/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 246
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/co_supervisora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 248
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/co_supervisora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 249
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/co_supervisora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 250
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/co_supervisora/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 251
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/co_supervisora/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 252
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/co_supervisora/neutral.png",
          "bytes": 846868,
          "sha256": "b96f3e565398ea507f2f9d74a3a01c8d364e85701e1743ae15d183943bfcc81f",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_supervisora/portrait.png",
          "bytes": 259905,
          "sha256": "dcbd4f080452f64f031e9c81107a6f4ea0cf5953f4671b1403774c0d3342ddbf",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_supervisora/thinking.png",
          "bytes": 904420,
          "sha256": "1bf650b141e0d1d824877ee52ea37492240d273bcdfd5f2551d6ac3a901a6d3c",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking",
            "serious"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/co_supervisora/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        },
        {
          "path": "images/characters/co_supervisora/thinking.png",
          "attributes": [
            "thinking",
            "serious"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/co_supervisora/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "co_solicitante",
      "name": "Edson",
      "color": "#F0C987",
      "image_tag": "co_solicitante",
      "source": {
        "path": "data/characters.rpy",
        "line": 131
      },
      "route_memberships": [
        {
          "route": "corporativo",
          "role": "stakeholder",
          "evidence": "data/routes.rpy"
        }
      ],
      "mappings": [
        {
          "attribute": "portrait",
          "path": "images/characters/co_solicitante/portrait.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 255
          }
        },
        {
          "attribute": "neutral",
          "path": "images/characters/co_solicitante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 256
          }
        },
        {
          "attribute": "thinking",
          "path": "images/characters/co_solicitante/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 257
          }
        },
        {
          "attribute": "positive",
          "path": "images/characters/co_solicitante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 259
          }
        },
        {
          "attribute": "enthusiastic",
          "path": "images/characters/co_solicitante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 260
          }
        },
        {
          "attribute": "confident",
          "path": "images/characters/co_solicitante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 261
          }
        },
        {
          "attribute": "concentrated",
          "path": "images/characters/co_solicitante/neutral.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 262
          }
        },
        {
          "attribute": "serious",
          "path": "images/characters/co_solicitante/thinking.png",
          "source": {
            "path": "data/characters.rpy",
            "line": 263
          }
        }
      ],
      "files": [
        {
          "path": "images/characters/co_solicitante/neutral.png",
          "bytes": 950580,
          "sha256": "185031ad90dcc9d492ba09170b4390257290bed086a724417fed93792f9ebea8",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "neutral",
          "mapped_attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_solicitante/portrait.png",
          "bytes": 241400,
          "sha256": "a4ababa305c18c48c0d52e4f7047aa98c15ff166d3b17ebf4787c8c3eef8eece",
          "dimensions": [
            520,
            430
          ],
          "filename_attribute": "portrait",
          "mapped_attributes": [
            "portrait"
          ],
          "mapped_in_characters_rpy": true
        },
        {
          "path": "images/characters/co_solicitante/thinking.png",
          "bytes": 1010480,
          "sha256": "ba2d6e4dd3d4bee46d767bdf516149e402dd3b1ced04e4463902c14c46f08c93",
          "dimensions": [
            1024,
            1536
          ],
          "filename_attribute": "thinking",
          "mapped_attributes": [
            "thinking",
            "serious"
          ],
          "mapped_in_characters_rpy": true
        }
      ],
      "alias_groups": [
        {
          "path": "images/characters/co_solicitante/neutral.png",
          "attributes": [
            "neutral",
            "positive",
            "enthusiastic",
            "confident",
            "concentrated"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        },
        {
          "path": "images/characters/co_solicitante/thinking.png",
          "attributes": [
            "thinking",
            "serious"
          ],
          "kind": "same_file_mapping",
          "does_not_prove_new_pose_or_outfit": true
        }
      ],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": "images/characters/co_solicitante/portrait.png",
      "has_visual_asset": true
    },
    {
      "id": "saude_npc_recepcao",
      "name": "Sônia",
      "color": "#8FA3B8",
      "image_tag": null,
      "source": {
        "path": "story/intermissoes/saude/mentoria_encontros.rpy",
        "line": 10
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "dialogue_npc",
          "evidence": "story/intermissoes/saude/mentoria_encontros.rpy"
        }
      ],
      "mappings": [],
      "files": [],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": null,
      "has_visual_asset": false
    },
    {
      "id": "saude_npc_ivo",
      "name": "Seu Ivo",
      "color": "#C49A6C",
      "image_tag": null,
      "source": {
        "path": "story/intermissoes/saude/mentoria_encontros.rpy",
        "line": 11
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "dialogue_npc",
          "evidence": "story/intermissoes/saude/mentoria_encontros.rpy"
        }
      ],
      "mappings": [],
      "files": [],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": null,
      "has_visual_asset": false
    },
    {
      "id": "saude_npc_celia",
      "name": "Dona Célia",
      "color": "#C58DBF",
      "image_tag": null,
      "source": {
        "path": "story/intermissoes/saude/mentoria_encontros.rpy",
        "line": 12
      },
      "route_memberships": [
        {
          "route": "saude",
          "role": "dialogue_npc",
          "evidence": "story/intermissoes/saude/mentoria_encontros.rpy"
        }
      ],
      "mappings": [],
      "files": [],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": null,
      "has_visual_asset": false
    },
    {
      "id": "st_npc_joana",
      "name": "Joana",
      "color": "#C9A0FF",
      "image_tag": null,
      "source": {
        "path": "story/intermissoes/startup/mentoria.rpy",
        "line": 10
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "dialogue_npc",
          "evidence": "story/intermissoes/startup/mentoria.rpy"
        }
      ],
      "mappings": [],
      "files": [],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": null,
      "has_visual_asset": false
    },
    {
      "id": "st_npc_rayane",
      "name": "Rayane",
      "color": "#FFB870",
      "image_tag": null,
      "source": {
        "path": "story/intermissoes/startup/mentoria.rpy",
        "line": 11
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "dialogue_npc",
          "evidence": "story/intermissoes/startup/mentoria.rpy"
        }
      ],
      "mappings": [],
      "files": [],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": null,
      "has_visual_asset": false
    },
    {
      "id": "st_npc_italo",
      "name": "Ítalo",
      "color": "#9FD3C7",
      "image_tag": null,
      "source": {
        "path": "story/intermissoes/startup/mentoria.rpy",
        "line": 12
      },
      "route_memberships": [
        {
          "route": "startup",
          "role": "dialogue_npc",
          "evidence": "story/intermissoes/startup/mentoria.rpy"
        }
      ],
      "mappings": [],
      "files": [],
      "alias_groups": [],
      "outfit_variants": [],
      "outfit_evidence": "No clothing marker in asset filenames; expressions and poses are not counted as outfits. Visual outfit comparison was not performed.",
      "portrait_path": null,
      "has_visual_asset": false
    }
  ],
  "backgrounds": [
    {
      "path": "images/bg/central_atendimento_manha.png",
      "bytes": 2482822,
      "sha256": "5c3b3c4fd38e48dc6d8b83c1634ddc0a6db16dd402f451541352470dc84797c0",
      "dimensions": [
        1536,
        1024
      ],
      "id": "central_atendimento_manha",
      "time": "manha",
      "location_group": "central_atendimento",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg central_atendimento_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 60
          }
        }
      ]
    },
    {
      "path": "images/bg/central_atendimento_tarde.png",
      "bytes": 2299086,
      "sha256": "6d4fdbbf3130931786ab9da7afebc16b7fdc2df149c60d1f02432aeccbe191f5",
      "dimensions": [
        1536,
        1024
      ],
      "id": "central_atendimento_tarde",
      "time": "tarde",
      "location_group": "central_atendimento",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg central_atendimento_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 61
          }
        }
      ]
    },
    {
      "path": "images/bg/cozinha_noite.png",
      "bytes": 2066076,
      "sha256": "79a9bfc09a2225b9181247becce07df8f00c5e5f28900d98d11de4c39fd3b9c8",
      "dimensions": [
        1536,
        1024
      ],
      "id": "cozinha_noite",
      "time": "noite",
      "location_group": "cozinha",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg cozinha_noite",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 31
          }
        }
      ]
    },
    {
      "path": "images/bg/demo_day_auditorio.png",
      "bytes": 2273045,
      "sha256": "d612e9ab8bc28f882ce4d9e067127aad8066e7661afac8622f45ecc2e56adcea",
      "dimensions": [
        1536,
        1024
      ],
      "id": "demo_day_auditorio",
      "time": null,
      "location_group": "demo_day_auditorio",
      "time_evidence": null,
      "mappings": [
        {
          "tag": "bg demo_day_auditorio",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 59
          }
        }
      ]
    },
    {
      "path": "images/bg/empresa_cafe_manha.png",
      "bytes": 2161879,
      "sha256": "dfafc31621aaf34ae23b9afbd77be5b3b7c40ea9cd1c7658b61b1fa725aaa5f3",
      "dimensions": [
        1536,
        1024
      ],
      "id": "empresa_cafe_manha",
      "time": "manha",
      "location_group": "empresa_cafe",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg empresa_cafe_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 25
          }
        }
      ]
    },
    {
      "path": "images/bg/empresa_cafe_tarde.png",
      "bytes": 2294071,
      "sha256": "57e6a14c4fba47435bde23deb1137a0695eaa4eb3d6b1a532ce468bc54761556",
      "dimensions": [
        1536,
        1024
      ],
      "id": "empresa_cafe_tarde",
      "time": "tarde",
      "location_group": "empresa_cafe",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg empresa_cafe_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 26
          }
        }
      ]
    },
    {
      "path": "images/bg/empresa_exterior_manha.png",
      "bytes": 2923837,
      "sha256": "7424bfa7c2910096680c45087eff75b64d8238998045d05f34068968c95d6ad3",
      "dimensions": [
        1536,
        1024
      ],
      "id": "empresa_exterior_manha",
      "time": "manha",
      "location_group": "empresa_exterior",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg empresa_exterior_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 45
          }
        }
      ]
    },
    {
      "path": "images/bg/empresa_exterior_noite.png",
      "bytes": 2609639,
      "sha256": "9fa2d3f6c2a809ef701402570cbbfe915f84f6bf3dae2829d44a9249537d2614",
      "dimensions": [
        1536,
        1024
      ],
      "id": "empresa_exterior_noite",
      "time": "noite",
      "location_group": "empresa_exterior",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg empresa_exterior_noite",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 46
          }
        }
      ]
    },
    {
      "path": "images/bg/escritorio_festa.png",
      "bytes": 2949290,
      "sha256": "8e7b9dbaac2db034e76bf6ed95e5009a9561b6fcc06741925b427ff6cc61f999",
      "dimensions": [
        1536,
        1024
      ],
      "id": "escritorio_festa",
      "time": null,
      "location_group": "escritorio_festa",
      "time_evidence": null,
      "mappings": []
    },
    {
      "path": "images/bg/escritorio_interior_festa.png",
      "bytes": 2377375,
      "sha256": "8a59463d05ba5aaa64d7dc0c64626cd411eee7483f445cb0f20e053e65259983",
      "dimensions": [
        1536,
        1024
      ],
      "id": "escritorio_interior_festa",
      "time": null,
      "location_group": "escritorio_interior_festa",
      "time_evidence": null,
      "mappings": [
        {
          "tag": "bg escritorio_interior_festa",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 49
          }
        }
      ]
    },
    {
      "path": "images/bg/escritorio_interior_manha.png",
      "bytes": 2359498,
      "sha256": "f6e5e83ccd4dcaf6da06d0636071dbe3f7ce856f418372de96596fb60540da7e",
      "dimensions": [
        1536,
        1024
      ],
      "id": "escritorio_interior_manha",
      "time": "manha",
      "location_group": "escritorio_interior",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg escritorio_interior_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 50
          }
        }
      ]
    },
    {
      "path": "images/bg/escritorio_interior_noite.png",
      "bytes": 1898440,
      "sha256": "3871134fcc9ad60b5e27f844be82b03d9ff2ad0ae2870bf9e15085275581df8d",
      "dimensions": [
        1536,
        1024
      ],
      "id": "escritorio_interior_noite",
      "time": "noite",
      "location_group": "escritorio_interior",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg escritorio_interior_noite",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 52
          }
        }
      ]
    },
    {
      "path": "images/bg/escritorio_interior_tarde.png",
      "bytes": 2271103,
      "sha256": "fcbec3927ff2a5e8f77afa61910414a64d415a7e2c2bfd48a5dfe22049930e45",
      "dimensions": [
        1536,
        1024
      ],
      "id": "escritorio_interior_tarde",
      "time": "tarde",
      "location_group": "escritorio_interior",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg escritorio_interior_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 51
          }
        }
      ]
    },
    {
      "path": "images/bg/escritorio_interior_vazio.png",
      "bytes": 2161790,
      "sha256": "f1a175085cb334ed0e4336b8ae6207e5d2b60e454064bdd67dfcf7b70c1c0ebf",
      "dimensions": [
        1536,
        1024
      ],
      "id": "escritorio_interior_vazio",
      "time": null,
      "location_group": "escritorio_interior_vazio",
      "time_evidence": null,
      "mappings": [
        {
          "tag": "bg escritorio_interior_vazio",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 53
          }
        }
      ]
    },
    {
      "path": "images/bg/escritorio_medica.png",
      "bytes": 2646907,
      "sha256": "101126c5f777ca6cc7dcd0ecde48f7930a5cc101f317c54662ea3c9d3ec9b206",
      "dimensions": [
        1536,
        1024
      ],
      "id": "escritorio_medica",
      "time": null,
      "location_group": "escritorio_medica",
      "time_evidence": null,
      "mappings": [
        {
          "tag": "bg escritorio_medica",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 23
          }
        }
      ]
    },
    {
      "path": "images/bg/fachada_instituto_tarde.png",
      "bytes": 2732133,
      "sha256": "90472f245374fa66f08c66191403eca905584d6e8dcde1086bc83c784ab2303b",
      "dimensions": [
        1536,
        1024
      ],
      "id": "fachada_instituto_tarde",
      "time": "tarde",
      "location_group": "fachada_instituto",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg fachada_instituto_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 21
          }
        }
      ]
    },
    {
      "path": "images/bg/quarto_manha.png",
      "bytes": 2318925,
      "sha256": "a7b2ef70488e04475cc92b6ef254991760d66eb8abd0c359ce1ca84c9b25a886",
      "dimensions": [
        1536,
        1024
      ],
      "id": "quarto_manha",
      "time": "manha",
      "location_group": "quarto",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg quarto_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 41
          }
        }
      ]
    },
    {
      "path": "images/bg/quarto_noite.png",
      "bytes": 2088522,
      "sha256": "05869f50d5ccefaef050d1021dfcb8f33baef59af6a9a44c4fb77d3273c94f74",
      "dimensions": [
        1536,
        1024
      ],
      "id": "quarto_noite",
      "time": "noite",
      "location_group": "quarto",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg quarto_noite",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 42
          }
        }
      ]
    },
    {
      "path": "images/bg/refeitorio_tarde.png",
      "bytes": 2374166,
      "sha256": "51eb13d350b0582c8f6ae6dceabee638fcca434e38ff30456e8200be836b494b",
      "dimensions": [
        1536,
        1024
      ],
      "id": "refeitorio_tarde",
      "time": "tarde",
      "location_group": "refeitorio",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg refeitorio_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 29
          }
        }
      ]
    },
    {
      "path": "images/bg/sala_arquivo_tarde.png",
      "bytes": 2452551,
      "sha256": "651365c8a60dacc7e74cab26594e20cd125e5660a2319a00e2a72801841e8a47",
      "dimensions": [
        1536,
        1024
      ],
      "id": "sala_arquivo_tarde",
      "time": "tarde",
      "location_group": "sala_arquivo",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg sala_arquivo_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 63
          }
        }
      ]
    },
    {
      "path": "images/bg/sala_reunioes_manha.png",
      "bytes": 2536997,
      "sha256": "b8f31dc6b791de0475c539302167854d990a7d7499f41cd9d3e11e0b9d05e3df",
      "dimensions": [
        1536,
        1024
      ],
      "id": "sala_reunioes_manha",
      "time": "manha",
      "location_group": "sala_reunioes",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg sala_reunioes_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 37
          }
        }
      ]
    },
    {
      "path": "images/bg/sala_reunioes_tarde.png",
      "bytes": 2359459,
      "sha256": "2f39a20062285a8840a2569811a6385a07e615ed5589c88eeba112778012b505",
      "dimensions": [
        1536,
        1024
      ],
      "id": "sala_reunioes_tarde",
      "time": "tarde",
      "location_group": "sala_reunioes",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg sala_reunioes_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 38
          }
        }
      ]
    },
    {
      "path": "images/bg/sala_servidores.png",
      "bytes": 2990695,
      "sha256": "5ea60f07394358ce2b71f77317228cf8218e9c8d4244aad84b2b37d8af9d55ed",
      "dimensions": [
        1536,
        1024
      ],
      "id": "sala_servidores",
      "time": null,
      "location_group": "sala_servidores",
      "time_evidence": null,
      "mappings": [
        {
          "tag": "bg sala_servidores",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 62
          }
        }
      ]
    },
    {
      "path": "images/bg/startup_coworking_manha.png",
      "bytes": 2632088,
      "sha256": "b9e78ca2d3155716563effe8d3c5d28928477b6b95ed4b36aedb3e0d8d1db08c",
      "dimensions": [
        1536,
        1024
      ],
      "id": "startup_coworking_manha",
      "time": "manha",
      "location_group": "startup_coworking",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg startup_coworking_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 55
          }
        }
      ]
    },
    {
      "path": "images/bg/startup_coworking_noite.png",
      "bytes": 2390319,
      "sha256": "92a3ac793002faca18d7dfff7721801ea39035406e3625adc8cfcf92ff3840b8",
      "dimensions": [
        1536,
        1024
      ],
      "id": "startup_coworking_noite",
      "time": "noite",
      "location_group": "startup_coworking",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg startup_coworking_noite",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 57
          }
        }
      ]
    },
    {
      "path": "images/bg/startup_coworking_tarde.png",
      "bytes": 2597221,
      "sha256": "5acfd65bf3e7745e3ec2b8a101cfaa38eda2b51f8bc1cddc3e6d1cfc0afcd7b5",
      "dimensions": [
        1536,
        1024
      ],
      "id": "startup_coworking_tarde",
      "time": "tarde",
      "location_group": "startup_coworking",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg startup_coworking_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 56
          }
        }
      ]
    },
    {
      "path": "images/bg/startup_terraco_noite.png",
      "bytes": 2631779,
      "sha256": "7938c9321537fcd5b9edddc20e7f4810af29e1e74df1de1f0cfeb9d4e3b13cce",
      "dimensions": [
        1536,
        1024
      ],
      "id": "startup_terraco_noite",
      "time": "noite",
      "location_group": "startup_terraco",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg startup_terraco_noite",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 58
          }
        }
      ]
    },
    {
      "path": "images/bg/tela_conquistas.png",
      "bytes": 2635675,
      "sha256": "d06451cb2aa6520dff2f9c6c4d31a4deebb7104bf365147c3b702f9d0a450302",
      "dimensions": [
        1536,
        1024
      ],
      "id": "tela_conquistas",
      "time": null,
      "location_group": "tela_conquistas",
      "time_evidence": null,
      "mappings": [
        {
          "tag": "bg tela_conquistas",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 18
          }
        },
        {
          "tag": "bg creditos",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 19
          }
        }
      ]
    },
    {
      "path": "images/bg/transito_dia.png",
      "bytes": 3221888,
      "sha256": "9c224df48815c01dfc37fff85dd1e8debbc7c1551d89bf6fc0c88e9b4819a635",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transito_dia",
      "time": "dia",
      "location_group": "transito",
      "time_evidence": "filename_suffix",
      "mappings": []
    },
    {
      "path": "images/bg/transito_manha.png",
      "bytes": 2718406,
      "sha256": "169873ce7a7bdc8af7918f6fba285399365adea114e1be0ae8c242245f308c22",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transito_manha",
      "time": "manha",
      "location_group": "transito",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg transito_manha",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 33
          }
        }
      ]
    },
    {
      "path": "images/bg/transito_noite.png",
      "bytes": 2717356,
      "sha256": "64ea01b5890e76c8128abb906fd9829e55eac039cbebcc73fb7e0fca3d7f8b0a",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transito_noite",
      "time": "noite",
      "location_group": "transito",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg transito_noite",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 35
          }
        }
      ]
    },
    {
      "path": "images/bg/transito_tarde.png",
      "bytes": 2709522,
      "sha256": "e3d5f2e2523c91bcc827f7005212ebc1fab96ebed3f029b7415ab2efc0d9c1ec",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transito_tarde",
      "time": "tarde",
      "location_group": "transito",
      "time_evidence": "filename_suffix",
      "mappings": [
        {
          "tag": "bg transito_tarde",
          "source": {
            "path": "data/backgrounds.rpy",
            "line": 34
          }
        }
      ]
    }
  ],
  "transitions": [
    {
      "path": "images/bg/transicao_calcada.png",
      "bytes": 3029736,
      "sha256": "e5205f5f9d9d23eeb457db9dc37061e7890702381c4ebc4b5e58dc45d2eedeaa",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transicao_calcada",
      "time": null,
      "location_group": "transicao_calcada",
      "time_evidence": null,
      "mappings": [],
      "mode": "calcada",
      "label": "A pé",
      "source": "data/mapa_cidade.rpy: MAPA_MEIOS and pasta_transicoes"
    },
    {
      "path": "images/bg/transicao_campus.png",
      "bytes": 2981341,
      "sha256": "9754346fc89d5c3da94af417552fcdd0a30b86d20541e225a2d014624900de71",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transicao_campus",
      "time": null,
      "location_group": "transicao_campus",
      "time_evidence": null,
      "mappings": [],
      "mode": "campus",
      "label": "A pé pelo campus",
      "source": "data/mapa_cidade.rpy: MAPA_MEIOS and pasta_transicoes"
    },
    {
      "path": "images/bg/transicao_elevador.png",
      "bytes": 2465125,
      "sha256": "9db96a467cc5adeb5a4178b339815797a81b463fa9fb37e1a30bf58d617a79d7",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transicao_elevador",
      "time": null,
      "location_group": "transicao_elevador",
      "time_evidence": null,
      "mappings": [],
      "mode": "elevador",
      "label": "Elevador",
      "source": "data/mapa_cidade.rpy: MAPA_MEIOS and pasta_transicoes"
    },
    {
      "path": "images/bg/transicao_escada.png",
      "bytes": 2562001,
      "sha256": "b833e103e4866ef26b610a86b0699d70e765a8736efe2c1ecd7a860d876ea442",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transicao_escada",
      "time": null,
      "location_group": "transicao_escada",
      "time_evidence": null,
      "mappings": [],
      "mode": "escada",
      "label": "Escada do casarão",
      "source": "data/mapa_cidade.rpy: MAPA_MEIOS and pasta_transicoes"
    },
    {
      "path": "images/bg/transicao_metro.png",
      "bytes": 2404555,
      "sha256": "fdcf2026a9d50d3ef3f6f0836f61ebbce0138c4cbbaca080c0fddaf24b961193",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transicao_metro",
      "time": null,
      "location_group": "transicao_metro",
      "time_evidence": null,
      "mappings": [],
      "mode": "metro",
      "label": "Metrô",
      "source": "data/mapa_cidade.rpy: MAPA_MEIOS and pasta_transicoes"
    },
    {
      "path": "images/bg/transicao_onibus.png",
      "bytes": 2470825,
      "sha256": "1867ca98b46a9a1512d7b3512ddf3b82432b9aed6538a7bffc33b3ec6a1dc6a8",
      "dimensions": [
        1536,
        1024
      ],
      "id": "transicao_onibus",
      "time": null,
      "location_group": "transicao_onibus",
      "time_evidence": null,
      "mappings": [],
      "mode": "onibus",
      "label": "Ônibus",
      "source": "data/mapa_cidade.rpy: MAPA_MEIOS and pasta_transicoes"
    }
  ],
  "map": {
    "base": {
      "path": "images/mapa/cidade_base.png",
      "bytes": 6768948,
      "sha256": "dcc33221104299a3fbc3884400e7f2f1123057dcc2923e4789254ff69835f71f",
      "dimensions": [
        2560,
        1440
      ]
    },
    "player_marker": {
      "path": "images/mapa/voce.png",
      "bytes": 31434,
      "sha256": "29d644d1f98c38a18eb9f2c184449a9fd200b39f455f5b72e3c57595531d10e9",
      "dimensions": [
        192,
        192
      ]
    },
    "places": [
      {
        "path": "images/mapa/lugares/republica.png",
        "bytes": 114149,
        "sha256": "44f615f94e8eda31174fc4745cbb04be2f54df79a766524a8202a368ec82cc84",
        "dimensions": [
          220,
          256
        ],
        "id": "republica",
        "nome": "República das Amendoeiras",
        "bairro": "laranjeiras",
        "ancora": [
          620,
          800
        ],
        "largura": 220,
        "balao": "acima",
        "voce": "esquerda",
        "interno": null,
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/predio_projeto.png",
        "bytes": 132874,
        "sha256": "dd1edbfbf370f674fdd95de2b4fc838ae8b990d146e8528a0769ae6365ecb5f6",
        "dimensions": [
          330,
          216
        ],
        "id": "predio_projeto",
        "nome": "Prédio da equipe (Polo de Tecnologia)",
        "bairro": "cidade_universitaria",
        "ancora": [
          1960,
          585
        ],
        "largura": 300,
        "balao": "acima",
        "voce": "esquerda",
        "interno": null,
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/praca_campus.png",
        "bytes": 96636,
        "sha256": "ff19ae4876b9170d21acf23c149c32c0b364e371c3e83c9d3a5ce9e17e5a9905",
        "dimensions": [
          250,
          172
        ],
        "id": "praca_campus",
        "nome": "Praça das Palmeiras",
        "bairro": "cidade_universitaria",
        "ancora": [
          2130,
          690
        ],
        "largura": 220,
        "balao": "abaixo",
        "voce": "esquerda",
        "interno": null,
        "predio": false,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/instituto.png",
        "bytes": 122443,
        "sha256": "df7e1856772198db08ac1f32e7f75435f6c0f947d158ea875ce47b1ce2695e1f",
        "dimensions": [
          310,
          200
        ],
        "id": "instituto",
        "nome": "Instituto (ambulatório)",
        "bairro": "cidade_universitaria",
        "ancora": [
          2390,
          520
        ],
        "largura": 270,
        "balao": "acima",
        "voce": "esquerda",
        "interno": null,
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/bandejao.png",
        "bytes": 100198,
        "sha256": "51e9744fbcc5e1160978f76a7a8d6895c4dd883df75fa0c1eea1d788d73f11e5",
        "dimensions": [
          290,
          160
        ],
        "id": "bandejao",
        "nome": "Bandejão da universidade",
        "bairro": "cidade_universitaria",
        "ancora": [
          2370,
          700
        ],
        "largura": 230,
        "balao": "abaixo",
        "voce": "esquerda",
        "interno": null,
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/casarao.png",
        "bytes": 172518,
        "sha256": "5d64d091425e94e819d86aeb051634dca9ca277383554754efc7cb25f0627473",
        "dimensions": [
          330,
          269
        ],
        "id": "casarao",
        "nome": "Casarão amarelo (Trocado)",
        "bairro": "botafogo",
        "ancora": [
          1000,
          1090
        ],
        "largura": 330,
        "balao": "acima",
        "voce": "esquerda",
        "interno": "escada",
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/cafe_esquina.png",
        "bytes": 44204,
        "sha256": "594ce0969627da85c21bd8c56ba2a9afaa735428d4cecfe0896afbf34647cdb9",
        "dimensions": [
          170,
          121
        ],
        "id": "cafe_esquina",
        "nome": "Café da esquina",
        "bairro": "botafogo",
        "ancora": [
          1225,
          1120
        ],
        "largura": 170,
        "balao": "direita",
        "voce": "abaixo",
        "interno": null,
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/orla.png",
        "bytes": 102551,
        "sha256": "88195a6b28160dfa32f3288a1a288b0ddf44ee0ff80ec1e7118c62fc47e1c476",
        "dimensions": [
          280,
          186
        ],
        "id": "orla",
        "nome": "Orla de Botafogo",
        "bairro": "botafogo",
        "ancora": [
          1440,
          1260
        ],
        "largura": 280,
        "balao": "direita",
        "voce": "esquerda",
        "interno": null,
        "predio": false,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/aterro.png",
        "bytes": 86659,
        "sha256": "1816f304582b91ff814ea1dd1be4b2616ea2c8bb4c5ab7a28ce550c18df4617d",
        "dimensions": [
          300,
          133
        ],
        "id": "aterro",
        "nome": "Parque do Aterro",
        "bairro": "aterro",
        "ancora": [
          1420,
          860
        ],
        "largura": 300,
        "balao": "direita",
        "voce": "esquerda",
        "interno": null,
        "predio": false,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/torre_vertice.png",
        "bytes": 171449,
        "sha256": "cbb42426eac90233d5af4a79f346c25219a011d37cdd3ecf05d16ea86ce0e409",
        "dimensions": [
          270,
          420
        ],
        "id": "torre_vertice",
        "nome": "Torre do Grupo Vértice",
        "bairro": "centro",
        "ancora": [
          1180,
          600
        ],
        "largura": 270,
        "balao": "esquerda",
        "voce": "direita",
        "interno": "elevador",
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/aceleradora.png",
        "bytes": 129330,
        "sha256": "d2048dfe64b909c5a331de806056bcca00ca058543f0c8fcc38a8e485e3faa3a",
        "dimensions": [
          320,
          198
        ],
        "id": "aceleradora",
        "nome": "Aceleradora Maré",
        "bairro": "cais_mare",
        "ancora": [
          1590,
          470
        ],
        "largura": 320,
        "balao": "direita",
        "voce": "esquerda",
        "interno": null,
        "predio": true,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      },
      {
        "path": "images/mapa/lugares/subestacao.png",
        "bytes": 99334,
        "sha256": "f97abcddd3091e32a8af7ec8813a76167b39e822798fc21179305b2db65eb3e4",
        "dimensions": [
          260,
          179
        ],
        "id": "subestacao",
        "nome": "Subestação Caju",
        "bairro": "caju",
        "ancora": [
          1380,
          270
        ],
        "largura": 260,
        "balao": "direita",
        "voce": "esquerda",
        "interno": null,
        "predio": false,
        "source": "data/mapa_cidade.rpy: MAPA_LUGARES"
      }
    ],
    "icons": [
      {
        "path": "images/mapa/icones/conversando.png",
        "bytes": 24184,
        "sha256": "1a482db1fdbe264a2b72ba60dd9466e30e39ee9e909582e6c9ef426a21db01b4",
        "dimensions": [
          192,
          192
        ],
        "id": "conversando",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      },
      {
        "path": "images/mapa/icones/estudando.png",
        "bytes": 32122,
        "sha256": "9688aa18fd49a3510a42279401f5799063af84994c05eed14fdbec863ff17286",
        "dimensions": [
          192,
          192
        ],
        "id": "estudando",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      },
      {
        "path": "images/mapa/icones/reuniao.png",
        "bytes": 36660,
        "sha256": "63fb1d21ae33ba569a0e4c520aa49c44d9da0091e24b7dfa8331ce39b7467964",
        "dimensions": [
          192,
          192
        ],
        "id": "reuniao",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      },
      {
        "path": "images/mapa/icones/celular.png",
        "bytes": 31624,
        "sha256": "9c998b3f7b307c8dc4ee517dac222c8fe0b7232db14c76cd6a82c9c42de50cbf",
        "dimensions": [
          192,
          192
        ],
        "id": "celular",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      },
      {
        "path": "images/mapa/icones/descansando.png",
        "bytes": 38516,
        "sha256": "664b6354b7653fe238a88134b12308ee97b22819a07eaaf3f4498a60600977c4",
        "dimensions": [
          192,
          192
        ],
        "id": "descansando",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      },
      {
        "path": "images/mapa/icones/observando.png",
        "bytes": 38389,
        "sha256": "adad94d5e87517c03d28a942b7d3b8310a10a2aff71df96e413dca29e8bf644d",
        "dimensions": [
          192,
          192
        ],
        "id": "observando",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      },
      {
        "path": "images/mapa/icones/programando.png",
        "bytes": 45715,
        "sha256": "8bf5fa697bf770a0e87c663569e4169ecc51a0b11a1f188676894d002fb219dd",
        "dimensions": [
          192,
          192
        ],
        "id": "programando",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      },
      {
        "path": "images/mapa/icones/cafe.png",
        "bytes": 33783,
        "sha256": "f8403a946c6eec519cf9f293876fe42645e4e4d3e480c5c7a9c88727002be52d",
        "dimensions": [
          192,
          192
        ],
        "id": "cafe",
        "source": "data/mapa_cidade.rpy: MAPA_ICONES"
      }
    ],
    "neighborhoods": {
      "laranjeiras": {
        "nome": "Laranjeiras",
        "pos": [
          620,
          930
        ]
      },
      "botafogo": {
        "nome": "Botafogo",
        "pos": [
          1150,
          1380
        ]
      },
      "aterro": {
        "nome": "Aterro",
        "pos": [
          1420,
          960
        ]
      },
      "centro": {
        "nome": "Centro",
        "pos": [
          1180,
          690
        ]
      },
      "cais_mare": {
        "nome": "Cais da Maré",
        "pos": [
          1590,
          560
        ]
      },
      "cidade_universitaria": {
        "nome": "Cidade Universitária",
        "pos": [
          2140,
          300
        ]
      },
      "caju": {
        "nome": "Caju",
        "pos": [
          1380,
          360
        ]
      }
    },
    "activities": {
      "programando": [
        "programando",
        "programando"
      ],
      "reuniao": [
        "em reunião",
        "reuniao"
      ],
      "cafe": [
        "tomando café",
        "cafe"
      ],
      "conversando": [
        "conversando",
        "conversando"
      ],
      "descansando": [
        "descansando",
        "descansando"
      ],
      "observando": [
        "observando usuários",
        "observando"
      ],
      "atendendo": [
        "atendendo",
        "observando"
      ],
      "estudando": [
        "estudando",
        "estudando"
      ],
      "celular": [
        "no celular",
        "celular"
      ],
      "computador": [
        "no computador",
        "celular"
      ]
    }
  },
  "items": [
    {
      "path": "images/items/alarme.png",
      "bytes": 2427399,
      "sha256": "d83ae8273760d7cc59bf2138b42b87db6ecb8c77268861d8e5b9fe80e8225ada",
      "dimensions": [
        1536,
        1024
      ],
      "id": "alarme",
      "mappings": [
        {
          "tag": "item alarme",
          "declared_path": "items/alarme.png",
          "source": {
            "path": "data/items.rpy",
            "line": 4
          }
        },
        {
          "tag": "item alarme_small",
          "declared_path": "items/alarme.png",
          "source": {
            "path": "data/items.rpy",
            "line": 5
          }
        },
        {
          "tag": "item alarme_idle",
          "declared_path": "items/alarme.png",
          "source": {
            "path": "data/items.rpy",
            "line": 6
          }
        },
        {
          "tag": "item alarme_hover",
          "declared_path": "items/alarme.png",
          "source": {
            "path": "data/items.rpy",
            "line": 7
          }
        }
      ]
    },
    {
      "path": "images/items/armario.png",
      "bytes": 1512417,
      "sha256": "fa5196251cd6633d594806eef03000530367900d1badabeacbe38b77355c5b5e",
      "dimensions": [
        1024,
        1024
      ],
      "id": "armario",
      "mappings": [
        {
          "tag": "item armario",
          "declared_path": "items/armario.png",
          "source": {
            "path": "data/items.rpy",
            "line": 10
          }
        },
        {
          "tag": "item armario_small",
          "declared_path": "items/armario.png",
          "source": {
            "path": "data/items.rpy",
            "line": 11
          }
        },
        {
          "tag": "item armario_idle",
          "declared_path": "items/armario.png",
          "source": {
            "path": "data/items.rpy",
            "line": 12
          }
        },
        {
          "tag": "item armario_hover",
          "declared_path": "items/armario.png",
          "source": {
            "path": "data/items.rpy",
            "line": 13
          }
        }
      ]
    },
    {
      "path": "images/items/bloco_de_notas.png",
      "bytes": 2172925,
      "sha256": "ea79b2c52f1ac54600bfb2547dc54005d8e4b40bf8047260722282066293e6be",
      "dimensions": [
        1024,
        1536
      ],
      "id": "bloco_de_notas",
      "mappings": [
        {
          "tag": "item bloco_de_notas",
          "declared_path": "items/bloco_de_notas.png",
          "source": {
            "path": "data/items.rpy",
            "line": 16
          }
        },
        {
          "tag": "item bloco_de_notas_small",
          "declared_path": "items/bloco_de_notas.png",
          "source": {
            "path": "data/items.rpy",
            "line": 17
          }
        },
        {
          "tag": "item bloco_de_notas_idle",
          "declared_path": "items/bloco_de_notas.png",
          "source": {
            "path": "data/items.rpy",
            "line": 18
          }
        },
        {
          "tag": "item bloco_de_notas_hover",
          "declared_path": "items/bloco_de_notas.png",
          "source": {
            "path": "data/items.rpy",
            "line": 19
          }
        }
      ]
    },
    {
      "path": "images/items/caneta.png",
      "bytes": 1246782,
      "sha256": "ab597bfb0c4314cf317a60cab7cbdf14737ecb05414957a6b865dd3dd20d98c8",
      "dimensions": [
        1536,
        1024
      ],
      "id": "caneta",
      "mappings": [
        {
          "tag": "item caneta",
          "declared_path": "items/caneta.png",
          "source": {
            "path": "data/items.rpy",
            "line": 22
          }
        },
        {
          "tag": "item caneta_small",
          "declared_path": "items/caneta.png",
          "source": {
            "path": "data/items.rpy",
            "line": 23
          }
        },
        {
          "tag": "item caneta_idle",
          "declared_path": "items/caneta.png",
          "source": {
            "path": "data/items.rpy",
            "line": 24
          }
        },
        {
          "tag": "item caneta_hover",
          "declared_path": "items/caneta.png",
          "source": {
            "path": "data/items.rpy",
            "line": 25
          }
        }
      ]
    },
    {
      "path": "images/items/celular.png",
      "bytes": 2326998,
      "sha256": "fd318829297422baccc92f18ba880f6ba1c9690b35f262887f44f217ed71c78e",
      "dimensions": [
        1024,
        1536
      ],
      "id": "celular",
      "mappings": [
        {
          "tag": "item celular",
          "declared_path": "items/celular.png",
          "source": {
            "path": "data/items.rpy",
            "line": 28
          }
        },
        {
          "tag": "item celular_small",
          "declared_path": "items/celular.png",
          "source": {
            "path": "data/items.rpy",
            "line": 29
          }
        },
        {
          "tag": "item celular_idle",
          "declared_path": "items/celular.png",
          "source": {
            "path": "data/items.rpy",
            "line": 30
          }
        },
        {
          "tag": "item celular_hover",
          "declared_path": "items/celular.png",
          "source": {
            "path": "data/items.rpy",
            "line": 31
          }
        }
      ]
    },
    {
      "path": "images/items/clock.png",
      "bytes": 1829920,
      "sha256": "df1db3d2f7cea09cd0ac3c5850f467f7e1d8f28b42eaa495458e647fe09c674b",
      "dimensions": [
        1024,
        1024
      ],
      "id": "clock",
      "mappings": []
    },
    {
      "path": "images/items/garrafinha.png",
      "bytes": 1597036,
      "sha256": "9b1474d091e5ca57b6192564b15df889d8356fc45561c20e655ccb090598d218",
      "dimensions": [
        1024,
        1024
      ],
      "id": "garrafinha",
      "mappings": [
        {
          "tag": "item garrafinha",
          "declared_path": "items/garrafinha.png",
          "source": {
            "path": "data/items.rpy",
            "line": 79
          }
        },
        {
          "tag": "item garrafinha_small",
          "declared_path": "items/garrafinha.png",
          "source": {
            "path": "data/items.rpy",
            "line": 80
          }
        },
        {
          "tag": "item garrafinha_idle",
          "declared_path": "items/garrafinha.png",
          "source": {
            "path": "data/items.rpy",
            "line": 81
          }
        },
        {
          "tag": "item garrafinha_hover",
          "declared_path": "items/garrafinha.png",
          "source": {
            "path": "data/items.rpy",
            "line": 82
          }
        }
      ]
    },
    {
      "path": "images/items/mochila.png",
      "bytes": 1736585,
      "sha256": "767feb209a7696a157778bb2b475623e6dc03c691f73ca4a449d9cac1ab8a0e4",
      "dimensions": [
        1024,
        1024
      ],
      "id": "mochila",
      "mappings": [
        {
          "tag": "mochila",
          "declared_path": "items/mochila.png",
          "source": {
            "path": "data/items.rpy",
            "line": 34
          }
        },
        {
          "tag": "item mochila",
          "declared_path": "items/mochila.png",
          "source": {
            "path": "data/items.rpy",
            "line": 35
          }
        },
        {
          "tag": "item mochila_small",
          "declared_path": "items/mochila.png",
          "source": {
            "path": "data/items.rpy",
            "line": 36
          }
        },
        {
          "tag": "item mochila_idle",
          "declared_path": "items/mochila.png",
          "source": {
            "path": "data/items.rpy",
            "line": 37
          }
        },
        {
          "tag": "item mochila_hover",
          "declared_path": "items/mochila.png",
          "source": {
            "path": "data/items.rpy",
            "line": 38
          }
        }
      ]
    },
    {
      "path": "images/items/mochila_aberta_vazia.png",
      "bytes": 1846149,
      "sha256": "0313d8699ee47656434b5731e014b8b1577a8ff29703dd9c42f86b55bd533bba",
      "dimensions": [
        1024,
        1024
      ],
      "id": "mochila_aberta_vazia",
      "mappings": [
        {
          "tag": "item mochila_aberta_vazia",
          "declared_path": "items/mochila_aberta_vazia.png",
          "source": {
            "path": "data/items.rpy",
            "line": 41
          }
        },
        {
          "tag": "item mochila_aberta_vazia_small",
          "declared_path": "items/mochila_aberta_vazia.png",
          "source": {
            "path": "data/items.rpy",
            "line": 42
          }
        },
        {
          "tag": "item mochila_aberta_vazia_idle",
          "declared_path": "items/mochila_aberta_vazia.png",
          "source": {
            "path": "data/items.rpy",
            "line": 43
          }
        },
        {
          "tag": "item mochila_aberta_vazia_hover",
          "declared_path": "items/mochila_aberta_vazia.png",
          "source": {
            "path": "data/items.rpy",
            "line": 44
          }
        }
      ]
    },
    {
      "path": "images/items/mochila_com_agua.png",
      "bytes": 1793653,
      "sha256": "98907fdf394fe4ab85fb796dafcedaef075d3609280297b054a35a6af2cc8ffc",
      "dimensions": [
        1024,
        1024
      ],
      "id": "mochila_com_agua",
      "mappings": [
        {
          "tag": "item mochila_com_agua",
          "declared_path": "items/mochila_com_agua.png",
          "source": {
            "path": "data/items.rpy",
            "line": 47
          }
        },
        {
          "tag": "item mochila_com_agua_small",
          "declared_path": "items/mochila_com_agua.png",
          "source": {
            "path": "data/items.rpy",
            "line": 48
          }
        },
        {
          "tag": "item mochila_com_agua_idle",
          "declared_path": "items/mochila_com_agua.png",
          "source": {
            "path": "data/items.rpy",
            "line": 49
          }
        },
        {
          "tag": "item mochila_com_agua_hover",
          "declared_path": "items/mochila_com_agua.png",
          "source": {
            "path": "data/items.rpy",
            "line": 50
          }
        }
      ]
    },
    {
      "path": "images/items/mochila_com_notebook.png",
      "bytes": 1843513,
      "sha256": "fbe14e9beb6e6bdb24d145c1c59e01887bae2e667674cbd4a142fd0dc8ecccab",
      "dimensions": [
        1024,
        1024
      ],
      "id": "mochila_com_notebook",
      "mappings": [
        {
          "tag": "item mochila_com_notebook",
          "declared_path": "items/mochila_com_notebook.png",
          "source": {
            "path": "data/items.rpy",
            "line": 53
          }
        },
        {
          "tag": "item mochila_com_notebook_small",
          "declared_path": "items/mochila_com_notebook.png",
          "source": {
            "path": "data/items.rpy",
            "line": 54
          }
        },
        {
          "tag": "item mochila_com_notebook_idle",
          "declared_path": "items/mochila_com_notebook.png",
          "source": {
            "path": "data/items.rpy",
            "line": 55
          }
        },
        {
          "tag": "item mochila_com_notebook_hover",
          "declared_path": "items/mochila_com_notebook.png",
          "source": {
            "path": "data/items.rpy",
            "line": 56
          }
        }
      ]
    },
    {
      "path": "images/items/notebook_aberto.png",
      "bytes": 1702366,
      "sha256": "e8a57acc8b78e23f221308f1fc22d334d524ead56cb0d1ea8181042190046287",
      "dimensions": [
        1024,
        1024
      ],
      "id": "notebook_aberto",
      "mappings": [
        {
          "tag": "item notebook_hover",
          "declared_path": "items/notebook_aberto.png",
          "source": {
            "path": "data/items.rpy",
            "line": 62
          }
        },
        {
          "tag": "item notebook_aberto",
          "declared_path": "items/notebook_aberto.png",
          "source": {
            "path": "data/items.rpy",
            "line": 66
          }
        },
        {
          "tag": "item notebook_aberto_small",
          "declared_path": "items/notebook_aberto.png",
          "source": {
            "path": "data/items.rpy",
            "line": 67
          }
        },
        {
          "tag": "item notebook_aberto_idle",
          "declared_path": "items/notebook_aberto.png",
          "source": {
            "path": "data/items.rpy",
            "line": 68
          }
        },
        {
          "tag": "item notebook_aberto_hover",
          "declared_path": "items/notebook_aberto.png",
          "source": {
            "path": "data/items.rpy",
            "line": 69
          }
        }
      ]
    },
    {
      "path": "images/items/notebook_fechado.png",
      "bytes": 1388152,
      "sha256": "d7dfcfafbcb8aaa9edb7b5c4c5c8eb739ee73b18fefa1e16b014dc489b8b495d",
      "dimensions": [
        1024,
        1024
      ],
      "id": "notebook_fechado",
      "mappings": [
        {
          "tag": "item notebook",
          "declared_path": "items/notebook_fechado.png",
          "source": {
            "path": "data/items.rpy",
            "line": 60
          }
        },
        {
          "tag": "item notebook_idle",
          "declared_path": "items/notebook_fechado.png",
          "source": {
            "path": "data/items.rpy",
            "line": 61
          }
        },
        {
          "tag": "item notebook_fechado",
          "declared_path": "items/notebook_fechado.png",
          "source": {
            "path": "data/items.rpy",
            "line": 72
          }
        },
        {
          "tag": "item notebook_fechado_small",
          "declared_path": "items/notebook_fechado.png",
          "source": {
            "path": "data/items.rpy",
            "line": 73
          }
        },
        {
          "tag": "item notebook_fechado_idle",
          "declared_path": "items/notebook_fechado.png",
          "source": {
            "path": "data/items.rpy",
            "line": 74
          }
        },
        {
          "tag": "item notebook_fechado_hover",
          "declared_path": "items/notebook_fechado.png",
          "source": {
            "path": "data/items.rpy",
            "line": 75
          }
        }
      ]
    }
  ],
  "duplicate_asset_hashes": [],
  "sources": [
    {
      "path": "data/character_names.rpy",
      "bytes": 2533,
      "sha256": "7ece7d21e8e3bfa69e23a8168a88642e3380b5898793125c23cada750ff627a6"
    },
    {
      "path": "data/characters.rpy",
      "bytes": 16155,
      "sha256": "7ea311ff6f3489acd87d4f84505981420096c297c61766ff1cea18aa91644372"
    },
    {
      "path": "data/backgrounds.rpy",
      "bytes": 3563,
      "sha256": "5425d8e92f16abf28206dfe4a5e54e3a9829e38ec558decc9204f3f1b0d7039c"
    },
    {
      "path": "data/items.rpy",
      "bytes": 4512,
      "sha256": "6abd8be4f19f08318d8f80da3a5d3cc274d43c569781eda3396c64cf42a156b5"
    },
    {
      "path": "data/mapa_cidade.rpy",
      "bytes": 9799,
      "sha256": "1b7a84c59f8486f69412cbf3199c353b7c04f4a29e35519e74542e0a8edf48a3"
    },
    {
      "path": "data/routes.rpy",
      "bytes": 9137,
      "sha256": "3f78a015987420a668c96c8fe53e8384db85bdea0b0d938495bf838eefcd00b9"
    },
    {
      "path": "story/intermissoes/startup/mentoria.rpy",
      "bytes": 16120,
      "sha256": "f200dc6000f4c516e6d431f10706ccdbcebc6c1b50c0ad3e973b45de17d84c4e"
    },
    {
      "path": "story/intermissoes/saude/mentoria_encontros.rpy",
      "bytes": 16236,
      "sha256": "94a549bb587e33184a4a7ca8625080e4349d3f511a4050228755cdb06d55487f"
    }
  ]
}
;
window.RW_MAP = {
  "source": {
    "root": "C:\\Users\\Felipe\\Documents\\GitHub\\Renpy Projects\\Requirements-Whisper",
    "commit": "d6b9403",
    "method": "Static AST literal extraction; no RenPy or project code executed",
    "files": [
      "game/data/mapa_cidade.rpy",
      "game/data/intermissoes_saude.rpy",
      "game/data/intermissoes_startup.rpy",
      "game/data/intermissoes_corporativo.rpy",
      "game/data/character_names.rpy",
      "game/data/friends_data.rpy",
      "game/logic/intermissao.rpy",
      "game/logic/energia.rpy",
      "game/scripts/mechanics/mapa_screen.rpy",
      "game/scripts/mechanics/intermissao_fluxo.rpy"
    ]
  },
  "map": {
    "base": "images/mapa/cidade_base.png",
    "tamanho": [
      2560,
      1440
    ],
    "voce": "images/mapa/voce.png",
    "pasta_icones": "images/mapa/icones/",
    "pasta_lugares": "images/mapa/lugares/",
    "pasta_transicoes": "images/bg/transicao_"
  },
  "neighborhoods": {
    "laranjeiras": {
      "nome": "Laranjeiras",
      "pos": [
        620,
        930
      ]
    },
    "botafogo": {
      "nome": "Botafogo",
      "pos": [
        1150,
        1380
      ]
    },
    "aterro": {
      "nome": "Aterro",
      "pos": [
        1420,
        960
      ]
    },
    "centro": {
      "nome": "Centro",
      "pos": [
        1180,
        690
      ]
    },
    "cais_mare": {
      "nome": "Cais da Maré",
      "pos": [
        1590,
        560
      ]
    },
    "cidade_universitaria": {
      "nome": "Cidade Universitária",
      "pos": [
        2140,
        300
      ]
    },
    "caju": {
      "nome": "Caju",
      "pos": [
        1380,
        360
      ]
    }
  },
  "places": {
    "republica": {
      "nome": "República das Amendoeiras",
      "bairro": "laranjeiras",
      "ancora": [
        620,
        800
      ],
      "largura": 220,
      "balao": "acima",
      "voce": "esquerda",
      "interno": null,
      "predio": true,
      "image": "images/mapa/lugares/republica.png"
    },
    "predio_projeto": {
      "nome": "Prédio da equipe (Polo de Tecnologia)",
      "bairro": "cidade_universitaria",
      "ancora": [
        1960,
        585
      ],
      "largura": 300,
      "balao": "acima",
      "voce": "esquerda",
      "interno": null,
      "predio": true,
      "image": "images/mapa/lugares/predio_projeto.png"
    },
    "praca_campus": {
      "nome": "Praça das Palmeiras",
      "bairro": "cidade_universitaria",
      "ancora": [
        2130,
        690
      ],
      "largura": 220,
      "balao": "abaixo",
      "voce": "esquerda",
      "interno": null,
      "predio": false,
      "image": "images/mapa/lugares/praca_campus.png"
    },
    "instituto": {
      "nome": "Instituto (ambulatório)",
      "bairro": "cidade_universitaria",
      "ancora": [
        2390,
        520
      ],
      "largura": 270,
      "balao": "acima",
      "voce": "esquerda",
      "interno": null,
      "predio": true,
      "image": "images/mapa/lugares/instituto.png"
    },
    "bandejao": {
      "nome": "Bandejão da universidade",
      "bairro": "cidade_universitaria",
      "ancora": [
        2370,
        700
      ],
      "largura": 230,
      "balao": "abaixo",
      "voce": "esquerda",
      "interno": null,
      "predio": true,
      "image": "images/mapa/lugares/bandejao.png"
    },
    "casarao": {
      "nome": "Casarão amarelo (Trocado)",
      "bairro": "botafogo",
      "ancora": [
        1000,
        1090
      ],
      "largura": 330,
      "balao": "acima",
      "voce": "esquerda",
      "interno": "escada",
      "predio": true,
      "image": "images/mapa/lugares/casarao.png"
    },
    "cafe_esquina": {
      "nome": "Café da esquina",
      "bairro": "botafogo",
      "ancora": [
        1225,
        1120
      ],
      "largura": 170,
      "balao": "direita",
      "voce": "abaixo",
      "interno": null,
      "predio": true,
      "image": "images/mapa/lugares/cafe_esquina.png"
    },
    "orla": {
      "nome": "Orla de Botafogo",
      "bairro": "botafogo",
      "ancora": [
        1440,
        1260
      ],
      "largura": 280,
      "balao": "direita",
      "voce": "esquerda",
      "interno": null,
      "predio": false,
      "image": "images/mapa/lugares/orla.png"
    },
    "aterro": {
      "nome": "Parque do Aterro",
      "bairro": "aterro",
      "ancora": [
        1420,
        860
      ],
      "largura": 300,
      "balao": "direita",
      "voce": "esquerda",
      "interno": null,
      "predio": false,
      "image": "images/mapa/lugares/aterro.png"
    },
    "torre_vertice": {
      "nome": "Torre do Grupo Vértice",
      "bairro": "centro",
      "ancora": [
        1180,
        600
      ],
      "largura": 270,
      "balao": "esquerda",
      "voce": "direita",
      "interno": "elevador",
      "predio": true,
      "image": "images/mapa/lugares/torre_vertice.png"
    },
    "aceleradora": {
      "nome": "Aceleradora Maré",
      "bairro": "cais_mare",
      "ancora": [
        1590,
        470
      ],
      "largura": 320,
      "balao": "direita",
      "voce": "esquerda",
      "interno": null,
      "predio": true,
      "image": "images/mapa/lugares/aceleradora.png"
    },
    "subestacao": {
      "nome": "Subestação Caju",
      "bairro": "caju",
      "ancora": [
        1380,
        270
      ],
      "largura": 260,
      "balao": "direita",
      "voce": "esquerda",
      "interno": null,
      "predio": false,
      "image": "images/mapa/lugares/subestacao.png"
    }
  },
  "home": "republica",
  "journeys": [
    {
      "from": "laranjeiras",
      "to": "botafogo",
      "minutes": 15,
      "mode": "onibus"
    },
    {
      "from": "laranjeiras",
      "to": "aterro",
      "minutes": 15,
      "mode": "onibus"
    },
    {
      "from": "laranjeiras",
      "to": "centro",
      "minutes": 20,
      "mode": "metro"
    },
    {
      "from": "laranjeiras",
      "to": "cais_mare",
      "minutes": 25,
      "mode": "metro"
    },
    {
      "from": "laranjeiras",
      "to": "cidade_universitaria",
      "minutes": 40,
      "mode": "onibus"
    },
    {
      "from": "laranjeiras",
      "to": "caju",
      "minutes": 35,
      "mode": "onibus"
    },
    {
      "from": "botafogo",
      "to": "aterro",
      "minutes": 15,
      "mode": "calcada"
    },
    {
      "from": "botafogo",
      "to": "centro",
      "minutes": 20,
      "mode": "metro"
    },
    {
      "from": "botafogo",
      "to": "cais_mare",
      "minutes": 25,
      "mode": "metro"
    },
    {
      "from": "botafogo",
      "to": "cidade_universitaria",
      "minutes": 30,
      "mode": "onibus"
    },
    {
      "from": "botafogo",
      "to": "caju",
      "minutes": 40,
      "mode": "onibus"
    },
    {
      "from": "aterro",
      "to": "centro",
      "minutes": 15,
      "mode": "calcada"
    },
    {
      "from": "aterro",
      "to": "cais_mare",
      "minutes": 20,
      "mode": "onibus"
    },
    {
      "from": "aterro",
      "to": "cidade_universitaria",
      "minutes": 35,
      "mode": "onibus"
    },
    {
      "from": "aterro",
      "to": "caju",
      "minutes": 30,
      "mode": "onibus"
    },
    {
      "from": "centro",
      "to": "cais_mare",
      "minutes": 15,
      "mode": "calcada"
    },
    {
      "from": "centro",
      "to": "cidade_universitaria",
      "minutes": 30,
      "mode": "onibus"
    },
    {
      "from": "centro",
      "to": "caju",
      "minutes": 20,
      "mode": "onibus"
    },
    {
      "from": "cais_mare",
      "to": "cidade_universitaria",
      "minutes": 25,
      "mode": "onibus"
    },
    {
      "from": "cais_mare",
      "to": "caju",
      "minutes": 15,
      "mode": "onibus"
    },
    {
      "from": "cidade_universitaria",
      "to": "caju",
      "minutes": 20,
      "mode": "onibus"
    }
  ],
  "place_journey_exceptions": [
    {
      "from": "cafe_esquina",
      "to": "casarao",
      "minutes": 0,
      "mode": "escada"
    }
  ],
  "same_neighborhood_minutes": 10,
  "same_neighborhood_modes": {
    "cidade_universitaria": "campus"
  },
  "transport_modes": {
    "onibus": {
      "nome": "Ônibus",
      "fundo": "transito_tarde",
      "som": "audio/effects/bus.ogg",
      "volume": 1.0
    },
    "metro": {
      "nome": "Metrô",
      "fundo": "transito_tarde",
      "som": "audio/effects/bus.ogg",
      "volume": 0.6
    },
    "calcada": {
      "nome": "A pé",
      "fundo": "transito_tarde",
      "som": "audio/effects/passos.ogg",
      "volume": 1.0
    },
    "campus": {
      "nome": "A pé pelo campus",
      "fundo": "fachada_instituto_tarde",
      "som": "audio/effects/steps.ogg",
      "volume": 1.0
    },
    "elevador": {
      "nome": "Elevador",
      "fundo": "escritorio_interior_vazio",
      "som": "audio/effects/ambiente_reuniao.ogg",
      "volume": 1.0
    },
    "escada": {
      "nome": "Escada do casarão",
      "fundo": "startup_coworking_tarde",
      "som": "audio/effects/passos.ogg",
      "volume": 1.0
    }
  },
  "activity_types": {
    "programando": [
      "programando",
      "programando"
    ],
    "reuniao": [
      "em reunião",
      "reuniao"
    ],
    "cafe": [
      "tomando café",
      "cafe"
    ],
    "conversando": [
      "conversando",
      "conversando"
    ],
    "descansando": [
      "descansando",
      "descansando"
    ],
    "observando": [
      "observando usuários",
      "observando"
    ],
    "atendendo": [
      "atendendo",
      "observando"
    ],
    "estudando": [
      "estudando",
      "estudando"
    ],
    "celular": [
      "no celular",
      "celular"
    ],
    "computador": [
      "no computador",
      "celular"
    ]
  },
  "action_icons": {
    "conversar": "conversando",
    "observar": "observando",
    "estudar": "estudando",
    "descansar": "descansando",
    "ajudar": "celular",
    "mentoria": "reuniao"
  },
  "transition_durations": [
    [
      0,
      1.0
    ],
    [
      10,
      1.5
    ],
    [
      25,
      1.8
    ],
    [
      999,
      2.0
    ]
  ],
  "marker_duration": 1.0,
  "text_card_duration": 1.0,
  "people": {
    "developer_ai": {
      "name": "Lucas",
      "portrait": "images/characters/developer_ai/portrait.png",
      "desc": "Especialista em IA e ML. Animado, detalhista, sempre com ideias inovadoras."
    },
    "developer_requirements": {
      "name": "Emily",
      "portrait": "images/characters/developer_requirements/portrait.png",
      "desc": "Especialista em requisitos, comunicativa, detalhista e proativa."
    },
    "developer_coding": {
      "name": "Joseph",
      "portrait": "images/characters/developer_coding/portrait.png",
      "desc": "Desenvolvedor sênior, crítico e experiente, já liderou vários projetos."
    },
    "developer_management": {
      "name": "Robert",
      "portrait": "images/characters/developer_management/portrait.png",
      "desc": "Gerente jovem, organizado, querido pela equipe."
    },
    "developer_quality": {
      "name": "Daiana",
      "portrait": "images/characters/developer_quality/portrait.png",
      "desc": "Apaixonada por ensinar e qualidade de software."
    },
    "developer_project": {
      "name": "Heitor",
      "portrait": "images/characters/developer_project/portrait.png",
      "desc": "Arquiteto de software e bancos, fala pouco, mas certeiro."
    },
    "developer_security": {
      "name": "Mateus",
      "portrait": "images/characters/developer_security/portrait.png",
      "desc": "Senior, fala devagar e preza segurança dos sistemas."
    },
    "developer_test": {
      "name": "César",
      "portrait": "images/characters/developer_test/portrait.png",
      "desc": "Jovem prodígio dos testes, faz tudo com eficiência."
    },
    "doutora_1": {
      "name": "Dra. Michelle",
      "portrait": "images/characters/doutora_1/portrait.png",
      "desc": "Experiente médica."
    },
    "doutora_2": {
      "name": "Dra. Nathalia",
      "portrait": "images/characters/doutora_2/portrait.png",
      "desc": "Jovem médica."
    },
    "st_mentora": {
      "name": "Tainá",
      "portrait": "images/characters/st_mentora/portrait.png",
      "desc": "Head de produto. Te ajuda a transformar queixa em requisito."
    },
    "st_techlead": {
      "name": "Otávio",
      "portrait": "images/characters/st_techlead/portrait.png",
      "desc": "CTO e cofundador. Arquitetura, dados e segurança."
    },
    "st_mobile": {
      "name": "Davi",
      "portrait": "images/characters/st_mobile/portrait.png",
      "desc": "Dev mobile. Topa um pair programming a qualquer hora."
    },
    "st_qualidade": {
      "name": "Lorena",
      "portrait": "images/characters/st_qualidade/portrait.png",
      "desc": "Qualidade e pesquisa com usuários. Lê todas as avaliações da loja."
    },
    "st_ceo": {
      "name": "Vinícius",
      "portrait": "images/characters/st_ceo/portrait.png",
      "desc": "CEO da Trocado. Sempre com um investidor na outra linha."
    },
    "st_estudante": {
      "name": "Bia",
      "portrait": "images/characters/st_estudante/portrait.png",
      "desc": "Estudante e beta tester. Anota tudo, até o cafezinho."
    },
    "co_mentora": {
      "name": "Valéria",
      "portrait": "images/characters/co_mentora/portrait.png",
      "desc": "Analista sênior de requisitos. Sua mentora no Projeto Farol. Começou atendendo telefone na central."
    },
    "co_legado": {
      "name": "Jorge",
      "portrait": "images/characters/co_legado/portrait.png",
      "desc": "Desenvolvedor do SGC desde 2008. Sabe onde cada regra nasceu. Caneca de 2008 inclusa."
    },
    "co_dev": {
      "name": "Kauã",
      "portrait": "images/characters/co_dev/portrait.png",
      "desc": "Dev do módulo Farol. Fã de código novo, aprendendo a respeitar o velho. Topa pair a qualquer hora."
    },
    "co_qualidade": {
      "name": "Ingrid",
      "portrait": "images/characters/co_qualidade/portrait.png",
      "desc": "Qualidade, testes e gestão de mudanças. Se não está registrado, não aconteceu."
    },
    "co_supervisora": {
      "name": "Rosângela",
      "portrait": "images/characters/co_supervisora/portrait.png",
      "desc": "Supervisora da central de atendimento. Conhece cada fila do SGC e cada número do SLA."
    },
    "co_solicitante": {
      "name": "Edson",
      "portrait": "images/characters/co_solicitante/portrait.png",
      "desc": "Coordenador de manutenção de campo. Abre chamado toda semana e quer saber o que foi feito."
    }
  },
  "routes": {
    "saude": {
      "mapa": {
        "musica": "music_office_relaxed",
        "inicio": "mesa",
        "pois": [
          {
            "id": "mesa",
            "nome": "Mesa da equipe",
            "lugar": "predio_projeto",
            "sub": "3º andar · mesa da equipe",
            "bg": "escritorio_interior_tarde",
            "abre": 1,
            "acoes": [],
            "icone": "programando"
          },
          {
            "id": "sala_reunioes",
            "nome": "Sala de reuniões",
            "lugar": "predio_projeto",
            "sub": "3º andar · sala de reuniões",
            "bg": "sala_reunioes_tarde",
            "abre": 1,
            "acoes": [
              "estudar"
            ],
            "icone": "reuniao"
          },
          {
            "id": "cafe",
            "nome": "Café",
            "lugar": "predio_projeto",
            "sub": "2º andar · copa",
            "bg": "empresa_cafe_tarde",
            "abre": 1,
            "acoes": [
              "descansar"
            ],
            "icone": "cafe"
          },
          {
            "id": "refeitorio",
            "nome": "Refeitório",
            "lugar": "predio_projeto",
            "sub": "térreo · refeitório",
            "bg": "refeitorio_tarde",
            "abre": 1,
            "acoes": [],
            "icone": "conversando"
          },
          {
            "id": "praca",
            "nome": "Praça em frente",
            "lugar": "praca_campus",
            "sub": "praça em frente ao prédio",
            "bg": "empresa_exterior_manha",
            "abre": 1,
            "acoes": [
              "descansar"
            ],
            "icone": "descansando"
          },
          {
            "id": "ambulatorio",
            "nome": "Ambulatório do Instituto",
            "lugar": "instituto",
            "sub": "ambulatório",
            "bg": "escritorio_medica",
            "abre": 2,
            "acoes": [
              "observar"
            ],
            "icone": "atendendo"
          },
          {
            "id": "servidores",
            "nome": "Sala de servidores",
            "lugar": "predio_projeto",
            "sub": "subsolo · sala de servidores",
            "bg": "sala_servidores",
            "abre": 6,
            "acoes": [],
            "icone": "computador"
          }
        ]
      },
      "pistas": {
        "saude_p_cpf": {
          "titulo": "O paciente sem CPF",
          "texto": "Na recepção do ambulatório, um paciente chegou sem documento. A recepcionista anotou o nome num papel para cadastrar depois, e a ficha ficou sem CPF.",
          "ate_semana": 2,
          "uso": "Semana 3: um fluxo alternativo do cadastro."
        },
        "saude_p_had": {
          "titulo": "A escala pela metade",
          "texto": "Na triagem, um paciente pulou duas perguntas da escala HAD no papel. A Dra. Nathalia não conseguiu fechar o escore e escreveu 'incompleta' na margem.",
          "ate_semana": 2,
          "uso": "Semana 3: a inspeção do requisito da HAD."
        },
        "saude_p_autosave": {
          "titulo": "O formulário que sumiu",
          "texto": "No ambulatório, a internet caiu no meio de uma consulta e o formulário quase pronto se perdeu. A médica refez as perguntas com o paciente esperando.",
          "ate_semana": 4,
          "uso": "Semana 5: o plano da primeira entrega."
        },
        "saude_p_papeis": {
          "titulo": "A senha emprestada",
          "texto": "A recepção entra no sistema com a senha da Dra. Nathalia, porque o perfil da recepção não abre a agenda. Tudo o que a recepção faz fica registrado como se fosse a médica.",
          "ate_semana": 6,
          "uso": "Semana 7: a revisão de papéis de acesso."
        },
        "saude_p_memoria": {
          "titulo": "O servidor que reinicia",
          "texto": "O servidor de testes é reiniciado toda madrugada por uma rotina automática. Nenhum teste roda mais de um dia seguido.",
          "ate_semana": 7,
          "uso": "Semana 8: o bug crítico antes do deploy."
        },
        "saude_p_backup": {
          "titulo": "O backup nunca restaurado",
          "texto": "A rotina de backup aparece verde todo dia há dois anos, mas ninguém nunca tentou restaurar uma cópia.",
          "ate_semana": 7,
          "uso": "Semana 8: o checklist de deploy."
        }
      },
      "extras": [
        {
          "id": "saude_extra_glossario",
          "title": "Glossário do projeto",
          "text": "Um glossário dá um sentido só a cada termo do domínio: histórico de saúde, carga tabágica (maços por dia vezes anos de fumo), retorno, escala HAD. Quando equipe e médicas usam a mesma palavra para a mesma coisa, o requisito não muda de sentido no caminho."
        },
        {
          "id": "saude_extra_fluxos",
          "title": "Fluxo alternativo e exceção",
          "text": "Fluxo alternativo é outro caminho que ainda chega ao objetivo, como o cadastro provisório do paciente sem CPF. Exceção é quando o objetivo não é alcançado e o sistema precisa reagir, como guardar o rascunho quando a conexão cai. Os dois entram no caso de uso, com o passo onde começam."
        },
        {
          "id": "saude_extra_acoplamento",
          "title": "Coesão e acoplamento",
          "text": "Um módulo coeso faz uma coisa só, como calcular as escalas. Acoplamento baixo quer dizer que mudar um módulo não obriga a mexer nos outros. Separar a gravação dos dados da regra de negócio reduz o acoplamento e facilita os testes."
        },
        {
          "id": "saude_extra_estimativa",
          "title": "Estimativa em equipe",
          "text": "No planning poker, todos mostram a estimativa ao mesmo tempo, e as diferenças grandes viram conversa: quem estimou alto costuma ver um risco que os outros não viram. Estime em tamanho relativo e compare com a capacidade real da equipe."
        },
        {
          "id": "saude_extra_revisao",
          "title": "O que olhar numa revisão de código",
          "text": "Comece pelo comportamento: o código faz o que o requisito pede, inclusive nas exceções? Depois, nomes claros, entradas validadas, dado sensível fora do log e testes junto da mudança. Comente o código, não a pessoa, e prefira revisões pequenas."
        },
        {
          "id": "saude_extra_piramide",
          "title": "Pirâmide de testes",
          "text": "Muitos testes de unidade (rápidos e baratos), menos testes de integração e poucos testes de ponta a ponta (lentos e frágeis). Com a pirâmide invertida, a pipeline demora e as falhas aparecem tarde."
        },
        {
          "id": "saude_extra_rollback",
          "title": "Plano de rollback",
          "text": "Antes do deploy, escreva como voltar: para qual versão, quem decide, em quanto tempo e o que acontece com os dados gravados na versão nova. Ensaie a volta em homologação. Rollback nunca testado é só uma esperança."
        }
      ],
      "mentoria": {
        "id": "saude_mentoria_ambulatorio",
        "titulo": "Um dia de ambulatório",
        "mentor": "doutora_2",
        "conquista": "mentoria_conq_saude",
        "passos": [
          {
            "n": 1,
            "semana_min": 2,
            "pista": "saude_p_had",
            "resumo": "Triagem e escala no papel"
          },
          {
            "n": 2,
            "semana_min": 3,
            "pista": null,
            "resumo": "O retorno de um paciente"
          },
          {
            "n": 3,
            "semana_min": 4,
            "pista": "saude_p_papeis",
            "resumo": "Quem vê o quê"
          },
          {
            "n": 4,
            "semana_min": 5,
            "pista": null,
            "resumo": "A consulta de 15 minutos"
          },
          {
            "n": 5,
            "semana_min": 6,
            "pista": null,
            "resumo": "A paciente testa o protótipo"
          }
        ]
      },
      "conquistas_extra": [
        {
          "id": "mentoria_conq_saude",
          "var": "mentoria_conq_saude",
          "title": "Olhar de Ambulatório",
          "desc": "Concluiu os cinco encontros com a Dra. Nathalia."
        }
      ],
      "weeks": {
        "1": {
          "dia": "Primeiro dia",
          "inicio": [
            16,
            0
          ],
          "bloco": 120,
          "mesmo_dia": false,
          "agenda": {
            "mesa": [
              "developer_requirements",
              "developer_coding"
            ],
            "sala_reunioes": [
              "developer_management"
            ],
            "cafe": [
              "developer_ai",
              "developer_test"
            ],
            "refeitorio": [
              "developer_quality",
              "developer_project"
            ],
            "praca": [
              "developer_security"
            ]
          },
          "fechados": {},
          "ajudar": {},
          "observar": {},
          "estudar": "saude_extra_glossario",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "saude_extra_glossario"
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "descansando",
                  "activity_label": "descansando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "futuro",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "2": {
          "dia": "Sexta",
          "inicio": [
            16,
            0
          ],
          "bloco": 210,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "developer_coding",
              "developer_security"
            ],
            "sala_reunioes": [
              "developer_management",
              "developer_project"
            ],
            "cafe": [
              "developer_requirements"
            ],
            "refeitorio": [
              "developer_quality",
              "developer_test"
            ],
            "praca": [
              "developer_ai"
            ],
            "ambulatorio": [
              "doutora_2",
              "doutora_1"
            ]
          },
          "fechados": {},
          "ajudar": {
            "developer_coding": null
          },
          "observar": {
            "ambulatorio": "saude_p_cpf"
          },
          "estudar": "saude_extra_fluxos",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "saude_extra_fluxos"
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "descansando",
                  "activity_label": "descansando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [
                {
                  "id": "doutora_2",
                  "name": "Dra. Nathalia",
                  "portrait": "images/characters/doutora_2/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                },
                {
                  "id": "doutora_1",
                  "name": "Dra. Michelle",
                  "portrait": "images/characters/doutora_1/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "saude_p_cpf",
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "3": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 210,
          "mesmo_dia": false,
          "agenda": {
            "mesa": [
              "developer_quality",
              "developer_ai"
            ],
            "sala_reunioes": [
              "developer_requirements",
              "developer_management"
            ],
            "cafe": [
              "developer_coding",
              "developer_test"
            ],
            "refeitorio": [
              "developer_project",
              "developer_security"
            ],
            "ambulatorio": [
              "doutora_2"
            ]
          },
          "fechados": {},
          "ajudar": {
            "developer_management": null
          },
          "observar": {
            "ambulatorio": "saude_p_autosave"
          },
          "estudar": "saude_extra_acoplamento",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "saude_extra_acoplamento"
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [
                {
                  "id": "doutora_2",
                  "name": "Dra. Nathalia",
                  "portrait": "images/characters/doutora_2/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "saude_p_autosave",
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "4": {
          "dia": "Sexta",
          "inicio": [
            11,
            30
          ],
          "bloco": 210,
          "mesmo_dia": false,
          "agenda": {
            "mesa": [
              "developer_security"
            ],
            "sala_reunioes": [
              "developer_management",
              "developer_project"
            ],
            "cafe": [
              "developer_requirements",
              "developer_quality"
            ],
            "refeitorio": [
              "developer_coding",
              "developer_test",
              "developer_ai"
            ],
            "ambulatorio": [
              "doutora_2",
              "doutora_1"
            ]
          },
          "fechados": {},
          "ajudar": {
            "developer_test": null
          },
          "observar": {
            "ambulatorio": "saude_p_autosave"
          },
          "estudar": "saude_extra_estimativa",
          "observar_amizade": {
            "ambulatorio": "doutora_1"
          },
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "saude_extra_estimativa"
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [
                {
                  "id": "doutora_2",
                  "name": "Dra. Nathalia",
                  "portrait": "images/characters/doutora_2/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                },
                {
                  "id": "doutora_1",
                  "name": "Dra. Michelle",
                  "portrait": "images/characters/doutora_1/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "saude_p_autosave",
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "5": {
          "dia": "Sexta",
          "inicio": [
            16,
            0
          ],
          "bloco": 210,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "developer_coding",
              "developer_test"
            ],
            "sala_reunioes": [
              "developer_management",
              "developer_requirements"
            ],
            "cafe": [
              "developer_ai"
            ],
            "refeitorio": [
              "developer_quality",
              "developer_project"
            ],
            "praca": [
              "developer_security"
            ],
            "ambulatorio": [
              "doutora_2"
            ]
          },
          "fechados": {},
          "ajudar": {
            "developer_coding": "saude_p_memoria",
            "developer_security": "saude_p_papeis"
          },
          "observar": {
            "ambulatorio": null
          },
          "estudar": "saude_extra_revisao",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "saude_extra_revisao"
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "descansando",
                  "activity_label": "descansando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [
                {
                  "id": "doutora_2",
                  "name": "Dra. Nathalia",
                  "portrait": "images/characters/doutora_2/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "6": {
          "dia": "Dia da codificação",
          "inicio": [
            16,
            0
          ],
          "bloco": 210,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "developer_coding",
              "developer_ai"
            ],
            "sala_reunioes": [
              "developer_project"
            ],
            "cafe": [
              "developer_requirements",
              "developer_quality"
            ],
            "refeitorio": [
              "developer_management"
            ],
            "praca": [
              "developer_test"
            ],
            "ambulatorio": [
              "doutora_2"
            ],
            "servidores": [
              "developer_security"
            ]
          },
          "fechados": {},
          "ajudar": {
            "developer_coding": "saude_p_memoria",
            "developer_security": "saude_p_backup"
          },
          "observar": {
            "ambulatorio": null
          },
          "estudar": "saude_extra_piramide",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "saude_extra_piramide"
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "descansando",
                  "activity_label": "descansando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [
                {
                  "id": "doutora_2",
                  "name": "Dra. Nathalia",
                  "portrait": "images/characters/doutora_2/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "computador",
                  "activity_label": "no computador",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "7": {
          "dia": "Dia dos testes",
          "inicio": [
            15,
            30
          ],
          "bloco": 210,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "developer_test",
              "developer_quality"
            ],
            "sala_reunioes": [
              "developer_management",
              "developer_project"
            ],
            "cafe": [
              "developer_coding"
            ],
            "refeitorio": [
              "developer_ai",
              "developer_requirements"
            ],
            "ambulatorio": [
              "doutora_2",
              "doutora_1"
            ],
            "servidores": [
              "developer_security"
            ]
          },
          "fechados": {},
          "ajudar": {
            "developer_test": "saude_p_memoria",
            "developer_security": "saude_p_backup"
          },
          "observar": {
            "ambulatorio": null
          },
          "estudar": "saude_extra_rollback",
          "observar_amizade": {
            "ambulatorio": "doutora_1"
          },
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "saude_extra_rollback"
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [
                {
                  "id": "doutora_2",
                  "name": "Dra. Nathalia",
                  "portrait": "images/characters/doutora_2/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                },
                {
                  "id": "doutora_1",
                  "name": "Dra. Michelle",
                  "portrait": "images/characters/doutora_1/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "computador",
                  "activity_label": "no computador",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "8": {
          "dia": "Último dia",
          "inicio": [
            9,
            30
          ],
          "bloco": 210,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "developer_requirements",
              "developer_management"
            ],
            "sala_reunioes": [
              "developer_project",
              "developer_quality"
            ],
            "cafe": [
              "developer_ai",
              "developer_coding"
            ],
            "praca": [
              "developer_test"
            ],
            "ambulatorio": [
              "doutora_2"
            ],
            "servidores": [
              "developer_security"
            ]
          },
          "fechados": {},
          "ajudar": {},
          "observar": {
            "ambulatorio": null
          },
          "estudar": null,
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "developer_requirements",
                  "name": "Emily",
                  "portrait": "images/characters/developer_requirements/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_management",
                  "name": "Robert",
                  "portrait": "images/characters/developer_management/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_reunioes",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "developer_project",
                  "name": "Heitor",
                  "portrait": "images/characters/developer_project/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_quality",
                  "name": "Daiana",
                  "portrait": "images/characters/developer_quality/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "developer_ai",
                  "name": "Lucas",
                  "portrait": "images/characters/developer_ai/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "developer_coding",
                  "name": "Joseph",
                  "portrait": "images/characters/developer_coding/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "praca",
              "place": "praca_campus",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_exterior_manha",
              "people": [
                {
                  "id": "developer_test",
                  "name": "César",
                  "portrait": "images/characters/developer_test/portrait.png",
                  "activity": "descansando",
                  "activity_label": "descansando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ambulatorio",
              "place": "instituto",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "escritorio_medica",
              "people": [
                {
                  "id": "doutora_2",
                  "name": "Dra. Nathalia",
                  "portrait": "images/characters/doutora_2/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "predio_projeto",
              "state": "aberto",
              "opens_week": 6,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [
                {
                  "id": "developer_security",
                  "name": "Mateus",
                  "portrait": "images/characters/developer_security/portrait.png",
                  "activity": "computador",
                  "activity_label": "no computador",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        }
      }
    },
    "startup": {
      "mapa": {
        "musica": "music_office_relaxed",
        "inicio": "mesa",
        "pois": [
          {
            "id": "mesa",
            "nome": "Mesa da equipe",
            "lugar": "casarao",
            "sub": "2º andar · mesa da equipe",
            "bg": "startup_coworking_tarde",
            "bg_semana": {
              "6": "startup_coworking_noite"
            },
            "abre": 1,
            "acoes": [],
            "icone": "programando"
          },
          {
            "id": "sala_vidro",
            "nome": "Sala de vidro",
            "lugar": "casarao",
            "sub": "2º andar · sala de vidro",
            "bg": "sala_reunioes_tarde",
            "abre": 1,
            "acoes": [
              "estudar"
            ],
            "icone": "reuniao"
          },
          {
            "id": "cafe",
            "nome": "Café da esquina",
            "lugar": "cafe_esquina",
            "sub": "térreo, na esquina",
            "bg": "empresa_cafe_tarde",
            "abre": 1,
            "acoes": [
              "descansar"
            ],
            "icone": "cafe"
          },
          {
            "id": "terraco",
            "nome": "Terraço",
            "lugar": "casarao",
            "sub": "terraço",
            "bg": "startup_terraco_noite",
            "abre": 1,
            "acoes": [
              "descansar"
            ],
            "icone": "descansando"
          },
          {
            "id": "ponto",
            "nome": "Ponto de ônibus",
            "lugar": "orla",
            "sub": "ponto do calçadão",
            "bg": "transito_tarde",
            "abre": 1,
            "acoes": [
              "descansar"
            ],
            "icone": "descansando"
          },
          {
            "id": "bandejao",
            "nome": "Bandejão da universidade",
            "lugar": "bandejao",
            "sub": "salão do bandejão",
            "bg": "refeitorio_tarde",
            "abre": 2,
            "acoes": [
              "observar"
            ],
            "icone": "conversando"
          },
          {
            "id": "aceleradora",
            "nome": "Aceleradora Maré",
            "lugar": "aceleradora",
            "sub": "auditório do galpão",
            "bg": "demo_day_auditorio",
            "abre": 6,
            "acoes": [],
            "icone": "reuniao"
          }
        ]
      },
      "pistas": {
        "st_p_cancelar": {
          "titulo": "Desistir no meio",
          "ate_semana": 2,
          "texto": "No bandejão, a Bia começou a lançar um suco de R$ 6, desistiu porque a amiga pagou e tocou em Cancelar. Na mesma hora conferiu a lista e o caderno: \"Depois do almoço duplicado, toda vez que eu desisto eu confiro se nada mudou.\"",
          "uso": "Semana 3: o caso do cancelamento."
        },
        "st_p_tunel": {
          "titulo": "Salvar duas vezes no subsolo",
          "ate_semana": 3,
          "texto": "No subsolo do bandejão o 4G cai. A Bia lançou o bandejão de R$ 4,50, a tela travou e ela tocou em Salvar de novo: apareceram dois. Antes, ela tinha lançado de propósito dois sucos de R$ 6, um dela e um da colega. Na lista, as duas duplas pareciam iguais.",
          "uso": "Semana 4: a causa do gasto duplicado."
        },
        "st_p_bolsa": {
          "titulo": "Só no dia da bolsa",
          "ate_semana": 4,
          "texto": "Na mesa da Bia, de cinco estudantes, três só abrem o app no dia em que a bolsa cai. Duas instalaram nesta semana e nunca lançaram um gasto. Só a Bia lança todo dia.",
          "uso": "Semana 5: a métrica do demo day."
        },
        "st_p_leitor": {
          "titulo": "A lixeira sem nome",
          "ate_semana": 5,
          "texto": "No clube das testers, o leitor de tela da Joana leu a lixeira do protótipo só como \"botão\". Ela não sabia qual gasto ia apagar.",
          "uso": "Semana 6: a revisão do seu PR."
        },
        "st_p_conexoes": {
          "titulo": "Conexões no limite",
          "ate_semana": 6,
          "texto": "No painel do banco, com umas duzentas pessoas usando ao mesmo tempo, as conexões abertas chegaram a 80% do limite. Cada função que acorda abre a própria conexão.",
          "uso": "Semana 7: o teste do pico."
        },
        "st_p_logs": {
          "titulo": "O e-mail no relatório de falhas",
          "ate_semana": 6,
          "texto": "O relatório de falhas do app manda o e-mail da pessoa junto com cada erro para o serviço de monitoramento. O Davi disse: \"depois eu tiro isso\".",
          "uso": "Semana 7: os logs da sincronização."
        },
        "st_p_loja": {
          "titulo": "Dois dias na fila da loja",
          "ate_semana": 7,
          "texto": "No histórico de envios, a última versão do beta ficou dois dias em revisão no Google. Uma anterior voltou rejeitada por falta do link da política de privacidade.",
          "uso": "Semana 8: como liberar a 1.0."
        },
        "st_p_retencao": {
          "titulo": "A única pergunta do ensaio",
          "ate_semana": 8,
          "texto": "No ensaio na Aceleradora Maré, a mentora ouviu o pitch inteiro e fez uma pergunta só: quantos dos que entraram há um mês ainda usam.",
          "uso": "Semana 8: o demo day."
        }
      },
      "extras": [
        {
          "id": "st_extra_kanban",
          "title": "Kanban e limite de trabalho em andamento",
          "text": "O quadro mostra o fluxo do trabalho: descoberta, pronto para desenvolver, fazendo, revisão, pronto. O limite de trabalho em andamento diz quantos cartões cabem em \"Fazendo\" ao mesmo tempo. Bateu o limite? Ninguém puxa cartão novo: termina um ou ajuda a destravar outro. Menos coisa aberta quer dizer menos espera e problemas aparecendo cedo."
        },
        {
          "id": "st_extra_episodio",
          "title": "Perguntas abertas e episódio",
          "text": "Pergunta aberta começa com \"como\", \"o que\" ou \"me conta\". Pergunta de sim ou não serve para confirmar, não para descobrir. Peça o episódio mais recente: quando foi, onde a pessoa estava, o que tentou fazer, o que aconteceu e o que fez depois. Anote as palavras dela, sem traduzir."
        },
        {
          "id": "st_extra_invest",
          "title": "INVEST para histórias",
          "text": "Uma boa história é Independente (dá para entregar sozinha), Negociável (é conversa, não contrato), Valiosa (alguém ganha com ela), Estimável (a equipe sabe o tamanho), Pequena (cabe num ciclo) e Testável (tem critério). \"Quero um app fácil\" falha em quase todas. \"Excluir um gasto com confirmação para o total voltar a ser confiável\" passa."
        },
        {
          "id": "st_extra_idempotencia",
          "title": "Idempotência numa página",
          "text": "Uma operação é idempotente quando repetir dá o mesmo resultado de fazer uma vez. Em rede instável, o app reenvia quando não sabe se deu certo. Receita: o app gera uma chave única por operação (o id do gasto); o servidor guarda as chaves que já recebeu e, se a mesma chegar de novo, devolve a resposta anterior sem gravar outra vez. \"Excluir o gasto X\" é idempotente; \"somar R$ 20 ao total\" não é."
        },
        {
          "id": "st_extra_coorte",
          "title": "Retenção por coorte",
          "text": "Coorte é o grupo que começou no mesmo período, como quem se cadastrou na semana da festa dos mil. Retenção da coorte é quantas dessas pessoas ainda fazem a ação que importa (lançar um gasto) depois de 1, 4 e 8 semanas. Olhar por coorte impede que um pico de cadastros esconda quem foi embora. Defina a ação e a janela antes de medir."
        },
        {
          "id": "st_extra_carga",
          "title": "O que medir num teste de carga",
          "text": "Defina o cenário (quantas pessoas, fazendo o quê, em que horário) e a meta (por exemplo, lista em até 2 s em 95% das vezes). Além do tempo, observe erros, conexões abertas no banco, filas e custo. Suba a carga aos poucos até ver onde quebra. Use dados fictícios, nunca dados reais de pessoas. Teste sem meta vira opinião."
        },
        {
          "id": "st_extra_rollout",
          "title": "Lançamento gradual nas lojas",
          "text": "Nas lojas, cada versão passa por revisão (horas ou dias) e uma instalação não se desfaz. Por isso: envie com folga, libere em etapas (no Google você escolhe a porcentagem; na Apple a liberação em fases leva sete dias), deixe o que é novo atrás de uma feature flag que desliga sem versão nova e acompanhe falhas e tempos no painel."
        }
      ],
      "mentoria": {
        "id": "st_mentoria_testers",
        "titulo": "Clube das Testers",
        "mentor": "st_qualidade",
        "conquista": "mentoria_conq_startup",
        "passos": [
          {
            "n": 1,
            "semana_min": 2,
            "pista": null,
            "resumo": "Apresentar o beta ao clube"
          },
          {
            "n": 2,
            "semana_min": 3,
            "pista": null,
            "resumo": "Cinco tarefas cronometradas"
          },
          {
            "n": 3,
            "semana_min": 4,
            "pista": "st_p_leitor",
            "resumo": "O leitor de tela da Joana"
          },
          {
            "n": 4,
            "semana_min": 5,
            "pista": null,
            "resumo": "Calouros e o pico"
          },
          {
            "n": 5,
            "semana_min": 6,
            "pista": null,
            "resumo": "O primeiro relato de bug do clube"
          }
        ]
      },
      "conquistas_extra": [
        {
          "id": "mentoria_conq_startup",
          "var": "mentoria_conq_startup",
          "title": "Clube das Testers",
          "desc": "Concluiu os cinco encontros do clube de testers com a Lorena e a Bia."
        }
      ],
      "weeks": {
        "1": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 120,
          "mesmo_dia": false,
          "agenda": {
            "mesa": [
              "st_mobile",
              "st_techlead"
            ],
            "sala_vidro": [
              "st_mentora"
            ],
            "cafe": [
              "st_qualidade"
            ],
            "terraco": [
              "st_ceo"
            ]
          },
          "fechados": {},
          "ajudar": {
            "st_mobile": null
          },
          "observar": {},
          "estudar": "st_extra_kanban",
          "atividade": {
            "st_mobile": [
              "programando",
              "Davi esperando o build no celular que trava"
            ],
            "st_techlead": [
              "programando",
              "Otávio revisando um PR, caneca na mão"
            ],
            "st_mentora": [
              "estudando",
              "Tainá reorganizando a coluna de descoberta"
            ],
            "st_qualidade": [
              "cafe",
              "Lorena lendo avaliações com um café"
            ],
            "st_ceo": [
              "celular",
              "Vinícius ensaiando o pitch para os vasos de planta"
            ]
          },
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_tarde",
              "people": [
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Davi esperando o build no celular que trava",
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Otávio revisando um PR, caneca na mão",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Tainá reorganizando a coluna de descoberta",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "st_extra_kanban"
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": "Lorena lendo avaliações com um café",
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_terraco_noite",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "celular",
                  "activity_label": "no celular",
                  "phrase": "Vinícius ensaiando o pitch para os vasos de planta",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "futuro",
              "opens_week": 2,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "2": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 210,
          "mesmo_dia": false,
          "agenda": {
            "mesa": [
              "st_techlead",
              "st_mobile"
            ],
            "sala_vidro": [
              "st_ceo"
            ],
            "cafe": [
              "st_mentora"
            ],
            "bandejao": [
              "st_estudante",
              "st_qualidade"
            ]
          },
          "fechados": {},
          "ajudar": {
            "st_techlead": null
          },
          "observar": {
            "bandejao": "st_p_cancelar"
          },
          "estudar": "st_extra_episodio",
          "atividade": {
            "st_techlead": [
              "programando",
              "Otávio passando decisões antigas a limpo"
            ],
            "st_mobile": [
              "celular",
              "Davi testando o app no Tijolo"
            ],
            "st_ceo": [
              "reuniao",
              "Vinícius saindo de uma call com o fundo"
            ],
            "st_mentora": [
              "cafe",
              "Tainá relendo as anotações da entrevista"
            ],
            "st_estudante": [
              "estudando",
              "Bia estudando Cálculo com um suco"
            ],
            "st_qualidade": [
              "observando",
              "Lorena com a Bia e duas amigas dela"
            ]
          },
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_tarde",
              "people": [
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Otávio passando decisões antigas a limpo",
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "celular",
                  "activity_label": "no celular",
                  "phrase": "Davi testando o app no Tijolo",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": "Vinícius saindo de uma call com o fundo",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "st_extra_episodio"
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": "Tainá relendo as anotações da entrevista",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_terraco_noite",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "st_estudante",
                  "name": "Bia",
                  "portrait": "images/characters/st_estudante/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Bia estudando Cálculo com um suco",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "observando",
                  "activity_label": "observando usuários",
                  "phrase": "Lorena com a Bia e duas amigas dela",
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "st_p_cancelar",
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "3": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 210,
          "mesmo_dia": false,
          "agenda": {
            "mesa": [
              "st_mobile",
              "st_mentora"
            ],
            "sala_vidro": [
              "st_techlead"
            ],
            "cafe": [
              "st_ceo"
            ],
            "bandejao": [
              "st_estudante",
              "st_qualidade"
            ]
          },
          "fechados": {},
          "ajudar": {},
          "observar": {
            "bandejao": "st_p_tunel"
          },
          "estudar": "st_extra_invest",
          "atividade": {
            "st_mobile": [
              "programando",
              "Davi ligando o protótipo da confirmação"
            ],
            "st_mentora": [
              "estudando",
              "Tainá escrevendo critérios"
            ],
            "st_techlead": [
              "programando",
              "Otávio cruzando registros do servidor"
            ],
            "st_ceo": [
              "estudando",
              "Vinícius lendo um livro de métricas"
            ],
            "st_estudante": [
              "estudando",
              "Bia no subsolo, estudando para a prova"
            ]
          },
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_tarde",
              "people": [
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Davi ligando o protótipo da confirmação",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Tainá escrevendo critérios",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Otávio cruzando registros do servidor",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "st_extra_invest"
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Vinícius lendo um livro de métricas",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_terraco_noite",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "st_estudante",
                  "name": "Bia",
                  "portrait": "images/characters/st_estudante/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Bia no subsolo, estudando para a prova",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "st_p_tunel",
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "4": {
          "dia": "Sexta",
          "inicio": [
            14,
            30
          ],
          "bloco": 210,
          "mesmo_dia": false,
          "agenda": {
            "mesa": [
              "st_mobile"
            ],
            "sala_vidro": [
              "st_ceo",
              "st_mentora"
            ],
            "cafe": [
              "st_techlead"
            ],
            "bandejao": [
              "st_estudante",
              "st_qualidade"
            ]
          },
          "fechados": {
            "terraco": "Fechado: arrumando a festa"
          },
          "ajudar": {},
          "observar": {
            "bandejao": "st_p_bolsa"
          },
          "estudar": "st_extra_idempotencia",
          "atividade": {
            "st_mobile": [
              "programando",
              "Davi montando a fila com id único"
            ],
            "st_ceo": [
              "reuniao",
              "Vinícius e Tainá escrevendo o post dos mil"
            ],
            "st_techlead": [
              "cafe",
              "Otávio fugindo do barulho com um café"
            ],
            "st_estudante": [
              "celular",
              "Bia mostrando o app para a república"
            ]
          },
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_tarde",
              "people": [
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Davi montando a fila com id único",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": "Vinícius e Tainá escrevendo o post dos mil",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "st_extra_idempotencia"
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": "Otávio fugindo do barulho com um café",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "fechado",
              "opens_week": 1,
              "closed_reason": "Fechado: arrumando a festa",
              "background": "startup_terraco_noite",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "st_estudante",
                  "name": "Bia",
                  "portrait": "images/characters/st_estudante/portrait.png",
                  "activity": "celular",
                  "activity_label": "no celular",
                  "phrase": "Bia mostrando o app para a república",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "st_p_bolsa",
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "5": {
          "dia": "Segunda",
          "inicio": [
            16,
            0
          ],
          "bloco": 210,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "st_techlead",
              "st_mobile"
            ],
            "sala_vidro": [
              "st_mentora"
            ],
            "cafe": [
              "st_ceo"
            ],
            "bandejao": [
              "st_estudante",
              "st_qualidade"
            ]
          },
          "fechados": {},
          "ajudar": {
            "st_techlead": "st_p_conexoes",
            "st_mobile": "st_p_logs"
          },
          "observar": {
            "bandejao": null
          },
          "estudar": "st_extra_coorte",
          "atividade": {
            "st_techlead": [
              "programando",
              "Otávio olhando o painel do banco da noite da festa"
            ],
            "st_mobile": [
              "programando",
              "Davi caçando um erro na fila de sincronização"
            ],
            "st_mentora": [
              "estudando",
              "Tainá atualizando a lista de riscos"
            ],
            "st_ceo": [
              "celular",
              "Vinícius refazendo o slide principal"
            ],
            "st_estudante": [
              "atendendo",
              "Bia ajudando a Rayane com o app"
            ]
          },
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_tarde",
              "people": [
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Otávio olhando o painel do banco da noite da festa",
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Davi caçando um erro na fila de sincronização",
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Tainá atualizando a lista de riscos",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "st_extra_coorte"
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "celular",
                  "activity_label": "no celular",
                  "phrase": "Vinícius refazendo o slide principal",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_terraco_noite",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "st_estudante",
                  "name": "Bia",
                  "portrait": "images/characters/st_estudante/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": "Bia ajudando a Rayane com o app",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "futuro",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "6": {
          "dia": "Terça",
          "inicio": [
            18,
            0
          ],
          "bloco": 180,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "st_mobile",
              "st_techlead"
            ],
            "cafe": [
              "st_estudante"
            ],
            "terraco": [
              "st_mentora",
              "st_qualidade"
            ],
            "aceleradora": [
              "st_ceo"
            ]
          },
          "fechados": {
            "bandejao": "Fechado à noite"
          },
          "ajudar": {
            "st_mobile": "st_p_loja",
            "st_techlead": "st_p_conexoes",
            "st_ceo": "st_p_retencao"
          },
          "observar": {
            "cafe": null
          },
          "estudar": "st_extra_carga",
          "atividade": {
            "st_mobile": [
              "programando",
              "Davi tirando prints para as lojas"
            ],
            "st_techlead": [
              "programando",
              "Otávio preparando o teste de carga"
            ],
            "st_estudante": [
              "observando",
              "Bia, Joana e Rayane testando a versão nova"
            ],
            "st_mentora": [
              "descansando",
              "Tainá respirando depois de uma reunião"
            ],
            "st_qualidade": [
              "estudando",
              "Lorena anotando o teste com calouros"
            ],
            "st_ceo": [
              "reuniao",
              "Vinícius ensaiando o pitch no palco"
            ]
          },
          "night_tint": true,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_noite",
              "people": [
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Davi tirando prints para as lojas",
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Otávio preparando o teste de carga",
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "st_extra_carga"
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "st_estudante",
                  "name": "Bia",
                  "portrait": "images/characters/st_estudante/portrait.png",
                  "activity": "observando",
                  "activity_label": "observando usuários",
                  "phrase": "Bia, Joana e Rayane testando a versão nova",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_terraco_noite",
              "people": [
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "descansando",
                  "activity_label": "descansando",
                  "phrase": "Tainá respirando depois de uma reunião",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Lorena anotando o teste com calouros",
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "fechado",
              "opens_week": 2,
              "closed_reason": "Fechado à noite",
              "background": "refeitorio_tarde",
              "people": [],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "aberto",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": "Vinícius ensaiando o pitch no palco",
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "7": {
          "dia": "Quarta",
          "inicio": [
            11,
            30
          ],
          "bloco": 180,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "st_techlead"
            ],
            "sala_vidro": [
              "st_mobile"
            ],
            "cafe": [
              "st_mentora"
            ],
            "bandejao": [
              "st_estudante",
              "st_qualidade"
            ],
            "aceleradora": [
              "st_ceo"
            ]
          },
          "fechados": {},
          "ajudar": {
            "st_mobile": "st_p_loja",
            "st_ceo": "st_p_retencao"
          },
          "observar": {
            "bandejao": null
          },
          "estudar": "st_extra_rollout",
          "atividade": {
            "st_techlead": [
              "programando",
              "Otávio comendo marmita de olho no teste de carga"
            ],
            "st_mobile": [
              "programando",
              "Davi preenchendo os formulários das lojas"
            ],
            "st_mentora": [
              "estudando",
              "Tainá reescrevendo o texto de exclusão de conta"
            ],
            "st_estudante": [
              "celular",
              "Bia na fila do bandejão"
            ],
            "st_ceo": [
              "reuniao",
              "Vinícius no segundo ensaio"
            ]
          },
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_tarde",
              "people": [
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Otávio comendo marmita de olho no teste de carga",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Davi preenchendo os formulários das lojas",
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "st_extra_rollout"
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Tainá reescrevendo o texto de exclusão de conta",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_terraco_noite",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "st_estudante",
                  "name": "Bia",
                  "portrait": "images/characters/st_estudante/portrait.png",
                  "activity": "celular",
                  "activity_label": "no celular",
                  "phrase": "Bia na fila do bandejão",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "aberto",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": "Vinícius no segundo ensaio",
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "8": {
          "dia": "Quarta",
          "inicio": [
            13,
            30
          ],
          "bloco": 210,
          "mesmo_dia": true,
          "agenda": {
            "mesa": [
              "st_mobile",
              "st_techlead"
            ],
            "sala_vidro": [
              "st_mentora"
            ],
            "bandejao": [
              "st_estudante",
              "st_qualidade"
            ],
            "aceleradora": [
              "st_ceo"
            ]
          },
          "fechados": {},
          "ajudar": {
            "st_ceo": "st_p_retencao"
          },
          "observar": {
            "bandejao": null
          },
          "estudar": null,
          "atividade": {
            "st_mobile": [
              "celular",
              "Davi de olho no painel"
            ],
            "st_techlead": [
              "programando",
              "Otávio com o painel e a caneca"
            ],
            "st_mentora": [
              "estudando",
              "Tainá rascunhando a retrospectiva"
            ],
            "st_estudante": [
              "atendendo",
              "Bia com os calouros da monitoria"
            ],
            "st_qualidade": [
              "observando",
              "Lorena observando calouros"
            ],
            "st_ceo": [
              "reuniao",
              "Vinícius no ensaio geral"
            ]
          },
          "night_tint": false,
          "poi_states": [
            {
              "id": "mesa",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_coworking_tarde",
              "people": [
                {
                  "id": "st_mobile",
                  "name": "Davi",
                  "portrait": "images/characters/st_mobile/portrait.png",
                  "activity": "celular",
                  "activity_label": "no celular",
                  "phrase": "Davi de olho no painel",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_techlead",
                  "name": "Otávio",
                  "portrait": "images/characters/st_techlead/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": "Otávio com o painel e a caneca",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_vidro",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "st_mentora",
                  "name": "Tainá",
                  "portrait": "images/characters/st_mentora/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": "Tainá rascunhando a retrospectiva",
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "cafe_esquina",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "terraco",
              "place": "casarao",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "startup_terraco_noite",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "ponto",
              "place": "orla",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "bandejao",
              "place": "bandejao",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "st_estudante",
                  "name": "Bia",
                  "portrait": "images/characters/st_estudante/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": "Bia com os calouros da monitoria",
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "st_qualidade",
                  "name": "Lorena",
                  "portrait": "images/characters/st_qualidade/portrait.png",
                  "activity": "observando",
                  "activity_label": "observando usuários",
                  "phrase": "Lorena observando calouros",
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aceleradora",
              "place": "aceleradora",
              "state": "aberto",
              "opens_week": 6,
              "closed_reason": null,
              "background": "demo_day_auditorio",
              "people": [
                {
                  "id": "st_ceo",
                  "name": "Vinícius",
                  "portrait": "images/characters/st_ceo/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": "Vinícius no ensaio geral",
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        }
      }
    },
    "corporativo": {
      "mapa": {
        "musica": "music_office_relaxed",
        "inicio": "baia",
        "lugares_fechados": {
          "subestacao": "Área restrita: só equipe de campo"
        },
        "longe": {
          "co_solicitante": [
            "subestacao",
            "celular",
            "em campo, sem sinal"
          ]
        },
        "pois": [
          {
            "id": "baia",
            "nome": "Baia do Farol",
            "lugar": "torre_vertice",
            "sub": "12º andar · baia do Farol",
            "bg": "escritorio_interior_tarde",
            "bg_semana": {
              "8": "escritorio_interior_noite"
            },
            "abre": 1,
            "acoes": [],
            "icone": "programando"
          },
          {
            "id": "central",
            "nome": "Central de atendimento",
            "lugar": "torre_vertice",
            "sub": "3º andar · central de atendimento",
            "bg": "central_atendimento_tarde",
            "abre": 1,
            "acoes": [
              "observar"
            ],
            "icone": "atendendo"
          },
          {
            "id": "cafe",
            "nome": "Café do térreo",
            "lugar": "torre_vertice",
            "sub": "térreo · café",
            "bg": "empresa_cafe_tarde",
            "abre": 1,
            "acoes": [
              "descansar"
            ],
            "icone": "cafe"
          },
          {
            "id": "refeitorio",
            "nome": "Refeitório",
            "lugar": "torre_vertice",
            "sub": "2º andar · refeitório",
            "bg": "refeitorio_tarde",
            "abre": 1,
            "acoes": [
              "descansar"
            ],
            "icone": "conversando"
          },
          {
            "id": "arquivo",
            "nome": "Sala do arquivo",
            "lugar": "torre_vertice",
            "sub": "subsolo · arquivo",
            "bg": "sala_arquivo_tarde",
            "abre": 1,
            "acoes": [
              "estudar"
            ],
            "icone": "estudando"
          },
          {
            "id": "sala_cab",
            "nome": "Sala do CAB",
            "lugar": "torre_vertice",
            "sub": "15º andar · sala do CAB",
            "bg": "sala_reunioes_tarde",
            "abre": 5,
            "acoes": [],
            "icone": "reuniao"
          },
          {
            "id": "servidores",
            "nome": "Sala de servidores",
            "lugar": "torre_vertice",
            "sub": "subsolo · servidores",
            "bg": "sala_servidores",
            "abre": 7,
            "acoes": [],
            "icone": "computador"
          },
          {
            "id": "aterro",
            "nome": "Parque do Aterro",
            "lugar": "aterro",
            "sub": "beira da baía",
            "bg": "transito_tarde",
            "bg_semana": {
              "8": "transito_noite"
            },
            "abre": 2,
            "acoes": [
              "descansar"
            ],
            "icone": "descansando"
          }
        ]
      },
      "pistas": {
        "co_p_ligacoes": {
          "titulo": "Três ligações em vinte minutos",
          "texto": "Na central, o Paulo atendeu três ligações de 'e o meu chamado?' em vinte minutos. Para cada uma, abriu quatro abas. Depois de cada ligação, fez um risquinho num post-it: 'só para eu saber quantas são'.",
          "ate_semana": 1,
          "uso": "Semana 2: a entrevista com Rosângela e Edson."
        },
        "co_p_vazio": {
          "titulo": "Três espaços no campo Solução",
          "texto": "No fim do turno, uma atendente fechou um chamado digitando três espaços no campo Solução. O SGC aceitou e marcou Resolvido.",
          "ate_semana": 2,
          "uso": "Semana 3: o caso limite da história do Edson."
        },
        "co_p_acentos": {
          "titulo": "A troca de codificação de 2014",
          "texto": "Em 2014 o banco do SGC saiu da Tia Neide para o Oracle novo e trocou de codificação. Textos antigos ainda guardam acentos de outro padrão: 'manutenção' aparece como 'manutenÃ§Ã£o' em relatórios velhos.",
          "ate_semana": 4,
          "uso": "Semana 5: o risco da carga do histórico."
        },
        "co_p_norte": {
          "titulo": "A hora do Norte",
          "texto": "Desde a migração de 2014, a rotina das 72 h grava o fechamento no horário de Brasília. No relatório das filiais do Norte, os chamados de senha parecem levar 73 h. A supervisora de Manaus reclamou em 2015; ninguém registrou.",
          "ate_semana": 5,
          "uso": "Semana 6: o teste de caracterização que falha."
        },
        "co_p_botao": {
          "titulo": "O botão que só sumiu",
          "texto": "Na homologação do SGC, com o perfil atendente, o botão Reabrir não aparecia num chamado de outro setor. Colando o endereço da ação no navegador, a reabertura funcionou.",
          "ate_semana": 6,
          "uso": "Semana 7: os testes de perfil."
        },
        "co_p_senha": {
          "titulo": "A linha provisória do build",
          "texto": "No script de build da integração, uma linha carrega o arquivo de configuração do usuário de serviço do SGC, com o comentário 'senha provisória - 2012'. Você e o Kauã não abriram o arquivo e registraram para verificar com a Ingrid.",
          "ate_semana": 6,
          "uso": "Semana 7: o caso da senha no repositório."
        },
        "co_p_parada": {
          "titulo": "Quanto tempo leva para voltar",
          "texto": "No ensaio de quinta, desfazer a janela inteira pelo backup levou 40 min. Reverter só a carga do histórico levou 6 min e não mexeu no resto.",
          "ate_semana": 7,
          "uso": "Semana 8: a decisão na janela."
        }
      },
      "extras": [
        {
          "id": "co_extra_itil",
          "title": "Incidente, problema e mudança",
          "text": "Incidente: algo parou e precisa voltar agora (a VPN do técnico caiu). Problema: a causa por trás de um ou mais incidentes, investigada com calma (por que a VPN cai toda segunda?). Mudança: alteração planejada em produção, com RFC, janela e plano de volta. Primeiro se restaura o serviço; depois se procura a causa, para evitar o próximo incidente. Mudança padrão é pré-aprovada; normal passa pelo CAB; emergencial é só para restaurar serviço."
        },
        {
          "id": "co_extra_reversa",
          "title": "Engenharia reversa de um banco",
          "text": "Para entender um banco sem documentação: conte registros por estado e por ano; procure gatilhos e rotinas agendadas, que mudam dados sem ninguém clicar; leia as restrições (chaves, campos obrigatórios), que mostram regras que o código não conta; compare datas, porque picos e valores estranhos costumam marcar uma mudança antiga. Anote cada achado com a fonte e confirme com quem usa."
        },
        {
          "id": "co_extra_casos_uso",
          "title": "Caso de uso ou história?",
          "text": "História de usuário cabe num cartão: quem, o quê e para quê. Ela abre a conversa e se fecha com critérios de aceitação. Caso de uso descreve o diálogo entre ator e sistema passo a passo, com fluxo principal, alternativos e exceções (SGC fora do ar, chamado de outra pessoa). Use história para priorizar e conversar; use caso de uso quando o fluxo tem muitos desvios ou depende de outro sistema. Os dois convivem: o UC01 detalha a história do Edson."
        },
        {
          "id": "co_extra_anticorrupcao",
          "title": "Camada anticorrupção",
          "text": "Quando um sistema novo conversa com um antigo, um tradutor no meio impede que o modelo velho contamine o novo. No Farol, a camada recebe o código de estado do SGC e entrega 'Resolvido'; recebe texto com acentos de 2008 e entrega texto legível. Regras: o Farol não lê tabela do SGC direto; toda tradução tem teste; se o SGC mudar, só a camada muda. É também o lugar certo para validar o que entra, como a descrição vazia vinda da integração."
        },
        {
          "id": "co_extra_rfc",
          "title": "Anatomia de uma RFC",
          "text": "Uma RFC responde: o que muda e o que não muda; por quê; impacto (quem usa, quais tabelas, o que para se falhar); quando (janela); como foi testado (regressão, ensaio); como voltar (plano de rollback com tempo estimado e critério de parada); quem responde por cada passo e quem fica de plantão. Diz também se a mudança é padrão, normal ou emergencial. O CAB não aprova intenção, aprova evidência."
        },
        {
          "id": "co_extra_caracterizacao",
          "title": "Teste de caracterização",
          "text": "Teste de caracterização registra o que o código faz hoje, certo ou errado. Escolha uma entrada real, rode o código, copie a saída para a verificação e dê ao teste o nome do comportamento ('rotina das 72 h fecha sem descrição'). Se o comportamento atual é um defeito, o teste o documenta e um registro de problema guarda a correção para depois, com RFC. A suíte vira uma rede: qualquer mudança que altere o comportamento acende um teste antes de chegar à central."
        },
        {
          "id": "co_extra_parada",
          "title": "Critério de parada",
          "text": "Critério de parada é a condição, combinada antes da janela, que manda voltar. Bom critério é medível ('zero registro corrompido'), tem dono (quem decide), tem hora limite (até quando dá para tentar) e diz qual passo volta (só a carga ou a janela toda). Saber quanto tempo cada volta leva faz parte do plano. Depois, registre: incidente se algo parou; problema se há causa a investigar."
        }
      ],
      "mentoria": {
        "id": "co_mentoria_causos",
        "titulo": "Causos do SGC",
        "mentor": "co_legado",
        "conquista": "mentoria_conq_corporativo",
        "passos": [
          {
            "n": 1,
            "semana_min": 2,
            "pista": null,
            "resumo": "A caneca de 2008 e o servidor Tia Neide"
          },
          {
            "n": 2,
            "semana_min": 3,
            "pista": "co_p_acentos",
            "resumo": "A troca de codificação de 2014"
          },
          {
            "n": 3,
            "semana_min": 4,
            "pista": "co_p_norte",
            "resumo": "O fuso do Norte"
          },
          {
            "n": 4,
            "semana_min": 5,
            "pista": null,
            "resumo": "O primeiro causo gravado no wiki"
          },
          {
            "n": 5,
            "semana_min": 6,
            "pista": null,
            "resumo": "O mapa dos causos"
          }
        ]
      },
      "conquistas_extra": [
        {
          "id": "mentoria_conq_corporativo",
          "var": "mentoria_conq_corporativo",
          "title": "Causos Registrados",
          "desc": "Concluiu os cinco encontros com o Jorge."
        }
      ],
      "weeks": {
        "1": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 120,
          "mesmo_dia": false,
          "agenda": {
            "baia": [
              "co_dev"
            ],
            "central": [
              "co_supervisora"
            ],
            "cafe": [
              "co_mentora"
            ],
            "arquivo": [
              "co_legado"
            ]
          },
          "fechados": {},
          "ajudar": {
            "co_dev": null
          },
          "observar": {
            "central": "co_p_ligacoes"
          },
          "estudar": "co_extra_itil",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [
                {
                  "id": "co_supervisora",
                  "name": "Rosângela",
                  "portrait": "images/characters/co_supervisora/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "co_p_ligacoes",
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "co_extra_itil"
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 7,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "futuro",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "2": {
          "dia": "Sexta",
          "inicio": [
            16,
            30
          ],
          "bloco": 180,
          "mesmo_dia": true,
          "agenda": {
            "baia": [
              "co_dev",
              "co_qualidade"
            ],
            "central": [
              "co_supervisora"
            ],
            "cafe": [
              "co_solicitante"
            ],
            "refeitorio": [
              "co_mentora"
            ],
            "arquivo": [
              "co_legado"
            ]
          },
          "fechados": {},
          "ajudar": {},
          "observar": {
            "central": "co_p_vazio"
          },
          "estudar": "co_extra_reversa",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "co_qualidade",
                  "name": "Ingrid",
                  "portrait": "images/characters/co_qualidade/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [
                {
                  "id": "co_supervisora",
                  "name": "Rosângela",
                  "portrait": "images/characters/co_supervisora/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": "co_p_vazio",
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_solicitante",
                  "name": "Edson",
                  "portrait": "images/characters/co_solicitante/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "co_extra_reversa"
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 7,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "3": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 180,
          "mesmo_dia": false,
          "agenda": {
            "baia": [
              "co_mentora"
            ],
            "central": [
              "co_supervisora",
              "co_solicitante"
            ],
            "cafe": [
              "co_dev"
            ],
            "refeitorio": [
              "co_qualidade"
            ],
            "arquivo": [
              "co_legado"
            ]
          },
          "fechados": {},
          "ajudar": {},
          "observar": {
            "central": null
          },
          "estudar": "co_extra_casos_uso",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [
                {
                  "id": "co_supervisora",
                  "name": "Rosângela",
                  "portrait": "images/characters/co_supervisora/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "co_solicitante",
                  "name": "Edson",
                  "portrait": "images/characters/co_solicitante/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "co_qualidade",
                  "name": "Ingrid",
                  "portrait": "images/characters/co_qualidade/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "co_extra_casos_uso"
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 7,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "4": {
          "dia": "Sexta",
          "inicio": [
            13,
            0
          ],
          "bloco": 180,
          "mesmo_dia": false,
          "agenda": {
            "baia": [
              "co_legado"
            ],
            "central": [
              "co_supervisora"
            ],
            "cafe": [
              "co_mentora",
              "co_qualidade"
            ],
            "refeitorio": [
              "co_dev"
            ]
          },
          "fechados": {},
          "ajudar": {},
          "observar": {
            "central": null
          },
          "estudar": "co_extra_anticorrupcao",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [
                {
                  "id": "co_supervisora",
                  "name": "Rosângela",
                  "portrait": "images/characters/co_supervisora/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "co_qualidade",
                  "name": "Ingrid",
                  "portrait": "images/characters/co_qualidade/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "co_extra_anticorrupcao"
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 7,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "5": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 180,
          "mesmo_dia": false,
          "agenda": {
            "baia": [
              "co_dev"
            ],
            "central": [
              "co_supervisora",
              "co_solicitante"
            ],
            "cafe": [
              "co_mentora"
            ],
            "arquivo": [
              "co_legado"
            ],
            "sala_cab": [
              "co_qualidade"
            ]
          },
          "fechados": {},
          "ajudar": {
            "co_qualidade": "co_p_botao"
          },
          "observar": {
            "central": null
          },
          "estudar": "co_extra_rfc",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [
                {
                  "id": "co_supervisora",
                  "name": "Rosângela",
                  "portrait": "images/characters/co_supervisora/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "co_solicitante",
                  "name": "Edson",
                  "portrait": "images/characters/co_solicitante/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "co_extra_rfc"
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "co_qualidade",
                  "name": "Ingrid",
                  "portrait": "images/characters/co_qualidade/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 7,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "6": {
          "dia": "Sexta",
          "inicio": [
            15,
            0
          ],
          "bloco": 180,
          "mesmo_dia": false,
          "agenda": {
            "baia": [
              "co_dev",
              "co_mentora"
            ],
            "central": [
              "co_supervisora"
            ],
            "cafe": [
              "co_solicitante"
            ],
            "arquivo": [
              "co_legado"
            ],
            "sala_cab": [
              "co_qualidade"
            ]
          },
          "fechados": {},
          "ajudar": {
            "co_dev": "co_p_senha",
            "co_qualidade": "co_p_botao"
          },
          "observar": {
            "central": null
          },
          "estudar": "co_extra_caracterizacao",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                },
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [
                {
                  "id": "co_supervisora",
                  "name": "Rosângela",
                  "portrait": "images/characters/co_supervisora/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_solicitante",
                  "name": "Edson",
                  "portrait": "images/characters/co_solicitante/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "co_extra_caracterizacao"
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [
                {
                  "id": "co_qualidade",
                  "name": "Ingrid",
                  "portrait": "images/characters/co_qualidade/portrait.png",
                  "activity": "reuniao",
                  "activity_label": "em reunião",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "futuro",
              "opens_week": 7,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "7": {
          "dia": "Quinta",
          "inicio": [
            14,
            0
          ],
          "bloco": 180,
          "mesmo_dia": false,
          "agenda": {
            "baia": [
              "co_dev"
            ],
            "central": [
              "co_supervisora"
            ],
            "cafe": [
              "co_mentora"
            ],
            "refeitorio": [
              "co_solicitante"
            ],
            "arquivo": [
              "co_legado"
            ],
            "servidores": [
              "co_qualidade"
            ]
          },
          "fechados": {},
          "ajudar": {
            "co_qualidade": "co_p_parada"
          },
          "observar": {
            "central": null
          },
          "estudar": "co_extra_parada",
          "atividade": {},
          "night_tint": false,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_tarde",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [
                {
                  "id": "co_supervisora",
                  "name": "Rosângela",
                  "portrait": "images/characters/co_supervisora/portrait.png",
                  "activity": "atendendo",
                  "activity_label": "atendendo",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "refeitorio_tarde",
              "people": [
                {
                  "id": "co_solicitante",
                  "name": "Edson",
                  "portrait": "images/characters/co_solicitante/portrait.png",
                  "activity": "conversando",
                  "activity_label": "conversando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": "co_extra_parada"
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 7,
              "closed_reason": null,
              "background": "sala_servidores",
              "people": [
                {
                  "id": "co_qualidade",
                  "name": "Ingrid",
                  "portrait": "images/characters/co_qualidade/portrait.png",
                  "activity": "computador",
                  "activity_label": "no computador",
                  "phrase": null,
                  "accepts_help": true,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        },
        "8": {
          "dia": "Sexta",
          "inicio": [
            18,
            0
          ],
          "bloco": 180,
          "mesmo_dia": false,
          "agenda": {
            "baia": [
              "co_dev",
              "co_qualidade"
            ],
            "cafe": [
              "co_mentora"
            ],
            "arquivo": [
              "co_legado"
            ]
          },
          "fechados": {
            "refeitorio": "Fechado depois das 18h",
            "servidores": "Reservada para a janela (abre às 23h30)"
          },
          "ajudar": {},
          "observar": {
            "central": null
          },
          "estudar": null,
          "atividade": {},
          "night_tint": true,
          "poi_states": [
            {
              "id": "baia",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "escritorio_interior_noite",
              "people": [
                {
                  "id": "co_dev",
                  "name": "Kauã",
                  "portrait": "images/characters/co_dev/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                },
                {
                  "id": "co_qualidade",
                  "name": "Ingrid",
                  "portrait": "images/characters/co_qualidade/portrait.png",
                  "activity": "programando",
                  "activity_label": "programando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "central",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "central_atendimento_tarde",
              "people": [],
              "fixed_actions": [
                "observar"
              ],
              "observation_available": true,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "cafe",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "empresa_cafe_tarde",
              "people": [
                {
                  "id": "co_mentora",
                  "name": "Valéria",
                  "portrait": "images/characters/co_mentora/portrait.png",
                  "activity": "cafe",
                  "activity_label": "tomando café",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": false
                }
              ],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "refeitorio",
              "place": "torre_vertice",
              "state": "fechado",
              "opens_week": 1,
              "closed_reason": "Fechado depois das 18h",
              "background": "refeitorio_tarde",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "arquivo",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 1,
              "closed_reason": null,
              "background": "sala_arquivo_tarde",
              "people": [
                {
                  "id": "co_legado",
                  "name": "Jorge",
                  "portrait": "images/characters/co_legado/portrait.png",
                  "activity": "estudando",
                  "activity_label": "estudando",
                  "phrase": null,
                  "accepts_help": false,
                  "is_mentor": true
                }
              ],
              "fixed_actions": [
                "estudar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "sala_cab",
              "place": "torre_vertice",
              "state": "aberto",
              "opens_week": 5,
              "closed_reason": null,
              "background": "sala_reunioes_tarde",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "servidores",
              "place": "torre_vertice",
              "state": "fechado",
              "opens_week": 7,
              "closed_reason": "Reservada para a janela (abre às 23h30)",
              "background": "sala_servidores",
              "people": [],
              "fixed_actions": [],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            },
            {
              "id": "aterro",
              "place": "aterro",
              "state": "aberto",
              "opens_week": 2,
              "closed_reason": null,
              "background": "transito_noite",
              "people": [],
              "fixed_actions": [
                "descansar"
              ],
              "observation_available": false,
              "observation_clue": null,
              "study_record": null
            }
          ]
        }
      }
    }
  },
  "actions": {
    "conversar": {
      "min": 30,
      "energia": 0,
      "nome": "Conversar",
      "recompensa": "Amizade"
    },
    "observar": {
      "min": 90,
      "energia": -1,
      "nome": "Observar o uso",
      "recompensa": "Pista de uso"
    },
    "estudar": {
      "min": 60,
      "energia": -1,
      "nome": "Estudar",
      "recompensa": "Registro extra"
    },
    "descansar": {
      "min": 60,
      "energia": 2,
      "nome": "Descansar",
      "recompensa": "Energia"
    },
    "ajudar": {
      "min": 90,
      "energia": -2,
      "nome": "Ajudar",
      "recompensa": "Amizade e pista técnica"
    },
    "mentoria": {
      "min": 90,
      "energia": -1,
      "nome": "Mentoria",
      "recompensa": "Amizade e passo da mentoria"
    }
  },
  "rules": {
    "initial_energy": 8,
    "max_energy": 10,
    "energy_states": {
      "Alta": [
        8,
        10
      ],
      "Boa": [
        4,
        7
      ],
      "Cansaço": [
        2,
        3
      ],
      "Exaustão": [
        0,
        1
      ]
    },
    "fatigue_time_penalty": {
      "energy_2_3": 30,
      "energy_0_1": 60
    },
    "overtime_time_penalty_max": 60,
    "minimum_block": 60,
    "same_day_minimum_before_penalties": 90,
    "end_block_energy_gain": 3,
    "go_home_early_minimum_minutes_remaining": 60,
    "go_home_early_energy_gain": 1,
    "home_trip_charges_time": false,
    "friendship_per_person_cap": 1.0,
    "friendship_total_cap": 2.0,
    "action_repetition": {
      "conversar": "once per person per intermission",
      "ajudar": "once per person per intermission",
      "observar": "once per POI per intermission",
      "estudar": "once total per intermission",
      "descansar": "once total per intermission",
      "mentoria": "once total per intermission"
    },
    "night_tint_rule": "planned intermission start hour >= 18, not current clock hour",
    "night_tint": "TintMatrix(#aab8ff) * BrightnessMatrix(-0.12)",
    "mentor_marker_rule": "week >= next step semana_min and incomplete arc; is_mentor alone is not availability",
    "home_button_return": "encerrar",
    "action_return": [
      "acao",
      "poi",
      "acao",
      "alvo"
    ]
  },
  "assets": [
    {
      "file": "images/mapa/cidade_base.png",
      "exists": true
    },
    {
      "file": "images/mapa/voce.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/republica.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/predio_projeto.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/praca_campus.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/instituto.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/bandejao.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/casarao.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/cafe_esquina.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/orla.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/aterro.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/torre_vertice.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/aceleradora.png",
      "exists": true
    },
    {
      "file": "images/mapa/lugares/subestacao.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/conversando.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/estudando.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/reuniao.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/celular.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/descansando.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/observando.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/programando.png",
      "exists": true
    },
    {
      "file": "images/mapa/icones/cafe.png",
      "exists": true
    },
    {
      "file": "images/bg/transicao_onibus.png",
      "exists": true
    },
    {
      "file": "images/bg/transicao_metro.png",
      "exists": true
    },
    {
      "file": "images/bg/transicao_calcada.png",
      "exists": true
    },
    {
      "file": "images/bg/transicao_campus.png",
      "exists": true
    },
    {
      "file": "images/bg/transicao_elevador.png",
      "exists": true
    },
    {
      "file": "images/bg/transicao_escada.png",
      "exists": true
    }
  ]
};
