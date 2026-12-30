# Keeps a choice of GNOME Web (default browser, web links, HTML) when Orbylis Web replaces it
libexecdir = join_paths(prefix, get_option('libexecdir'))

install_data('orbylis-web-defaults', install_dir: libexecdir, install_mode: 'rwxr-xr-x')

test('web-defaults', find_program('sh'), args: [files('test.sh'), files('orbylis-web-defaults')])
