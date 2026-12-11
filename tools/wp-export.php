<?php
/**
 * Exporta o conteúdo publicado do WordPress do Tecnocracia em JSON (somente leitura).
 *
 * Uso (no servidor, sem gravar nada lá):
 *   ssh <servidor> 'cd <pasta-do-wordpress> && wp --skip-plugins --skip-themes eval-file -' \
 *     < tools/wp-export.php > export.raw
 * Se o PHP padrão da linha de comando for antigo, defina WP_CLI_PHP com o caminho de um PHP 8.3.
 *
 * O JSON sai entre os marcadores @@JSON-BEGIN@@ e @@JSON-END@@, porque o PHP
 * do servidor imprime avisos de "Deprecated" no meio da saída.
 *
 * Privacidade: não exporta e-mail, IP nem user agent de comentaristas.
 */

global $wpdb;

/** HTML permitido nos comentários exportados. */
$comment_allowed = [
	'a'          => [ 'href' => true, 'title' => true ],
	'p'          => [],
	'br'         => [],
	'em'         => [],
	'i'          => [],
	'strong'     => [],
	'b'          => [],
	'blockquote' => [],
	'code'       => [],
	'pre'        => [],
	'ul'         => [],
	'ol'         => [],
	'li'         => [],
];

$out = [
	'generated' => gmdate( 'c' ),
	'site'      => [
		'name'          => get_option( 'blogname' ),
		'description'   => get_option( 'blogdescription' ),
		'home'          => home_url( '/' ),
		'posts_per_page'=> (int) get_option( 'posts_per_page' ),
		'timezone'      => wp_timezone_string(),
		'theme_mods'    => get_option( 'theme_mods_savona-lite' ),
		'site_icon'     => get_site_icon_url(),
	],
	'posts'       => [],
	'terms'       => [],
	'comments'    => [],
	'menus'       => [],
	'attachments' => [],
	'widgets'     => [],
];

// Posts e páginas publicados.
$posts = get_posts( [
	'post_type'        => [ 'post', 'page' ],
	'post_status'      => 'publish',
	'numberposts'      => -1,
	'orderby'          => 'ID',
	'order'            => 'ASC',
	'suppress_filters' => false,
] );

foreach ( $posts as $p ) {
	$GLOBALS['post'] = $p;
	setup_postdata( $p );

	// Mesmo HTML que o WP gera hoje (wpautop, shortcodes do core, embeds em cache,
	// srcset/width/height/lazy), sem os filtros dos plugins.
	$html = apply_filters( 'the_content', $p->post_content );

	$thumb_id = get_post_thumbnail_id( $p->ID );

	$out['posts'][] = [
		'id'             => $p->ID,
		'type'           => $p->post_type,
		'slug'           => $p->post_name,
		'title'          => $p->post_title,
		'title_rendered' => get_the_title( $p ),
		'excerpt'        => $p->post_excerpt,
		'date'           => $p->post_date,
		'date_gmt'       => $p->post_date_gmt,
		'modified'       => $p->post_modified,
		'modified_gmt'   => $p->post_modified_gmt,
		'parent'         => $p->post_parent,
		'menu_order'     => $p->menu_order,
		'comment_status' => $p->comment_status,
		'permalink'      => get_permalink( $p ),
		'content_raw'    => $p->post_content,
		'content_html'   => $html,
		'has_blocks'     => has_blocks( $p->post_content ),
		'categories'     => wp_get_post_terms( $p->ID, 'category', [ 'fields' => 'slugs' ] ),
		'tags'           => array_map(
			fn( $t ) => [ 'slug' => $t->slug, 'name' => $t->name ],
			wp_get_post_terms( $p->ID, 'post_tag' )
		),
		'thumbnail'      => $thumb_id ? ( function ( $id ) {
			$full = wp_get_attachment_image_src( $id, 'full' );
			return [
				'url'    => $full ? $full[0] : '',
				'width'  => $full ? (int) $full[1] : 0,
				'height' => $full ? (int) $full[2] : 0,
				'srcset' => (string) wp_get_attachment_image_srcset( $id, 'full' ),
				'alt'    => get_post_meta( $id, '_wp_attachment_image_alt', true ),
			];
		} )( $thumb_id ) : null,
		'seo_title'      => get_post_meta( $p->ID, '_yoast_wpseo_title', true ),
		'seo_desc'       => get_post_meta( $p->ID, '_yoast_wpseo_metadesc', true ),
		'old_slugs'      => get_post_meta( $p->ID, '_wp_old_slug' ),
	];
}
wp_reset_postdata();

// Termos (categorias e tags), inclusive vazios.
foreach ( [ 'category', 'post_tag' ] as $tax ) {
	foreach ( get_terms( [ 'taxonomy' => $tax, 'hide_empty' => false ] ) as $t ) {
		$out['terms'][] = [
			'taxonomy'    => $tax,
			'id'          => $t->term_id,
			'slug'        => $t->slug,
			'name'        => $t->name,
			'description' => $t->description,
			'count'       => $t->count,
			'parent'      => $t->parent,
		];
	}
}

// Comentários aprovados de posts e páginas publicados.
$rows = $wpdb->get_results(
	"SELECT c.comment_ID, c.comment_post_ID, c.comment_author, c.comment_author_url,
	        c.comment_date, c.comment_date_gmt, c.comment_content, c.comment_type, c.comment_parent
	   FROM {$wpdb->comments} c
	   JOIN {$wpdb->posts} p ON p.ID = c.comment_post_ID
	  WHERE c.comment_approved = '1' AND p.post_status = 'publish'
	  ORDER BY c.comment_date_gmt ASC"
);
foreach ( $rows as $c ) {
	$type = $c->comment_type ?: 'comment';
	$url  = esc_url_raw( trim( $c->comment_author_url ) );
	if ( in_array( $url, [ 'http://', 'https://' ], true ) ) {
		$url = '';
	}
	$item = [
		'id'       => (int) $c->comment_ID,
		'post_id'  => (int) $c->comment_post_ID,
		'parent'   => (int) $c->comment_parent,
		'type'     => $type,
		'author'   => wp_strip_all_tags( html_entity_decode( $c->comment_author, ENT_QUOTES, 'UTF-8' ) ),
		'url'      => $url,
		'date'     => $c->comment_date,
		'date_gmt' => $c->comment_date_gmt,
	];
	if ( in_array( $type, [ 'pingback', 'trackback' ], true ) ) {
		$item['html'] = '';
	} else {
		$html         = wp_kses( $c->comment_content, $comment_allowed );
		$html         = make_clickable( $html );
		$html         = wpautop( wptexturize( $html ) );
		$item['html'] = wp_rel_ugc( $html );
	}
	$out['comments'][] = $item;
}

// Menus.
foreach ( wp_get_nav_menus() as $m ) {
	$items = [];
	foreach ( (array) wp_get_nav_menu_items( $m->term_id ) as $i ) {
		$items[] = [
			'id'     => $i->ID,
			'parent' => (int) $i->menu_item_parent,
			'order'  => $i->menu_order,
			'title'  => $i->title,
			'url'    => $i->url,
		];
	}
	$out['menus'][] = [ 'slug' => $m->slug, 'name' => $m->name, 'items' => $items ];
}
$out['site']['nav_menu_locations'] = get_option( 'theme_mods_savona-lite' )['nav_menu_locations'] ?? null;

// Anexos (para redirecionar páginas de anexo para o post-pai).
foreach ( $wpdb->get_results( "SELECT ID, post_name, post_parent FROM {$wpdb->posts} WHERE post_type = 'attachment'" ) as $a ) {
	$out['attachments'][] = [
		'id'     => (int) $a->ID,
		'slug'   => $a->post_name,
		'parent' => (int) $a->post_parent,
		'url'    => wp_get_attachment_url( $a->ID ),
	];
}

// Widgets da sidebar (referência para o tema).
$out['widgets']['sidebars'] = get_option( 'sidebars_widgets' );
foreach ( [ 'widget_block', 'widget_text', 'widget_custom_html', 'widget_categories', 'widget_tag_cloud', 'widget_recent-posts', 'widget_search', 'widget_archives' ] as $w ) {
	$out['widgets'][ $w ] = get_option( $w );
}

echo "\n@@JSON-BEGIN@@\n";
echo wp_json_encode( $out, JSON_UNESCAPED_UNICODE | JSON_UNESCAPED_SLASHES );
echo "\n@@JSON-END@@\n";
