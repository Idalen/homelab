resource "local_file" "ansible_inventory" {
  filename = "${path.module}/../../../shared/inventory/multi-scrobbler.yml"

  content = yamlencode({
    all = {
      children = {
        multi_scrobbler = {
          hosts = {
            multi-scrobbler-lxc = {
              ansible_host = module.lxc.ip_address
              ansible_user = "root"
            }
          }
        }
      }
    }
  })
}
